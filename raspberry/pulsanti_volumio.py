#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pulsanti_volumio.py - pulsanti ROSSO (spegnimento) e GIALLO (riavvio)
del lettore volumio_zk_mt21 (Raspberry Pi 4 con Volumio 3 o 4).

Collegamenti (pulsante tra GPIO e GND, premuto = livello 0):
    ROSSO  -> GPIO12 (pin 32)  spegnimento  (/sbin/shutdown -h now)
    GIALLO -> GPIO13 (pin 33)  riavvio      (/sbin/shutdown -r now)
    GND comune -> pin 34

Regole:
    - il comando parte quando il pulsante resta premuto per 2 s;
    - un pulsante conta solo dopo essere stato visto rilasciato per almeno
      0,2 s dall'avvio (tasto tenuto all'accensione o filo in corto: niente);
    - antirimbalzo: un rilascio piu' corto di 50 ms non azzera il conteggio;
    - ROSSO e GIALLO premuti insieme: nessun comando finche' non vengono
      rilasciati entrambi;
    - dopo un comando inviato il servizio non ne manda altri.

Lettura dei GPIO: character device /dev/gpiochipN con le ioctl della uAPI v2
del kernel Linux (kernel 5.10 o successivo), solo libreria standard Python
(compatibile con Python 3.7). Lettura ogni 50 ms.

Uso:
    sudo python3 pulsanti_volumio.py          (servizio vero)
    sudo python3 pulsanti_volumio.py --prova  (non spegne: scrive soltanto)
"""

import argparse
import errno
import glob
import os
import re
import signal
import struct
import subprocess
import sys
import time

# ---------------------------------------------------------------------------
# Impostazioni
# ---------------------------------------------------------------------------
GPIO_ROSSO = 12
GPIO_GIALLO = 13
DURATA_PRESSIONE = 2.0      # secondi di pressione continua per il comando
TEMPO_ARMAMENTO = 0.2       # rilascio minimo dall'avvio prima di contare
TEMPO_RIMBALZO = 0.05       # rilascio piu' corto di cosi' = rimbalzo
PERIODO_LETTURA = 0.05      # una lettura ogni 50 ms
TOLLERANZA = 1e-6           # margine per gli arrotondamenti dei tempi
PREFISSO_CHIP = "pinctrl-bcm"   # Pi 4: pinctrl-bcm2711
CONSUMATORE = "pulsanti-volumio"

SPEGNI = "spegni"
RIAVVIA = "riavvia"
COMANDI = {
    SPEGNI: ["/sbin/shutdown", "-h", "now"],
    RIAVVIA: ["/sbin/shutdown", "-r", "now"],
}
DESCRIZIONE_COMANDO = {
    SPEGNI: "spegnimento",
    RIAVVIA: "riavvio",
}
PROVA_TESTO = {
    SPEGNI: "PROVA: avrei spento il Raspberry (/sbin/shutdown -h now)",
    RIAVVIA: "PROVA: avrei riavviato il Raspberry (/sbin/shutdown -r now)",
}


def scrivi_log(messaggio):
    """Scrive un messaggio su stdout (finisce nel journal di systemd)."""
    print(messaggio, flush=True)


# ---------------------------------------------------------------------------
# Logica dei pulsanti (provabile senza hardware)
# ---------------------------------------------------------------------------
class Pulsante(object):
    """Stato di un pulsante: armamento, antirimbalzo e pressione lunga.

    aggiorna(premuto, adesso) va chiamato a ogni lettura con lo stato
    letto (True = premuto) e il tempo in secondi (time.monotonic()).
    Restituisce True una sola volta per pressione, quando la pressione
    continua raggiunge la durata richiesta.
    """

    def __init__(self, nome, durata=DURATA_PRESSIONE,
                 armamento=TEMPO_ARMAMENTO, rimbalzo=TEMPO_RIMBALZO):
        self.nome = nome
        self.durata = durata
        self.armamento = armamento
        self.rimbalzo = rimbalzo
        self.armato = False            # visto rilasciato abbastanza a lungo
        self._inizio_rilascio = None   # inizio del rilascio in corso
        self._inizio_pressione = None  # inizio della pressione valida
        self._consumata = False        # pressione gia' usata o annullata

    @property
    def in_pressione(self):
        """True se c'e' una pressione valida in corso (anche consumata)."""
        return self._inizio_pressione is not None

    @property
    def consumata(self):
        """True se la pressione in corso ha gia' dato il comando o e' annullata."""
        return self._consumata

    def tempo_premuto(self, adesso):
        """Secondi dall'inizio della pressione in corso (0 se nessuna)."""
        if self._inizio_pressione is None:
            return 0.0
        return adesso - self._inizio_pressione

    def annulla(self):
        """La pressione in corso non dara' piu' comandi: serve un rilascio."""
        if self._inizio_pressione is not None:
            self._consumata = True

    def aggiorna(self, premuto, adesso):
        if premuto:
            self._inizio_rilascio = None
            if not self.armato:
                return False
            if self._inizio_pressione is None:
                self._inizio_pressione = adesso
                self._consumata = False
            if (not self._consumata and
                    adesso - self._inizio_pressione >= self.durata - TOLLERANZA):
                self._consumata = True
                return True
            return False

        # rilasciato
        if self._inizio_rilascio is None:
            self._inizio_rilascio = adesso
        durata_rilascio = adesso - self._inizio_rilascio
        if not self.armato:
            if durata_rilascio >= self.armamento - TOLLERANZA:
                self.armato = True
            return False
        if (self._inizio_pressione is not None and
                durata_rilascio >= self.rimbalzo - TOLLERANZA):
            self._inizio_pressione = None
            self._consumata = False
        return False


class Controllore(object):
    """Regole dei due pulsanti: ROSSO = spegni, GIALLO = riavvia.

    aggiorna(rosso_premuto, giallo_premuto, adesso) restituisce SPEGNI,
    RIAVVIA oppure None. Dopo un comando non ne restituisce altri finche'
    non si chiama riattiva() (usato in prova e se il comando fallisce).
    """

    def __init__(self, durata=DURATA_PRESSIONE, scrivi=None):
        self.rosso = Pulsante("ROSSO", durata)
        self.giallo = Pulsante("GIALLO", durata)
        self.durata = durata
        self.scrivi = scrivi if scrivi is not None else (lambda testo: None)
        self.bloccato = False
        self.comando_inviato = False
        self._avvisato = {"ROSSO": False, "GIALLO": False}

    def riattiva(self):
        """Permette di nuovo un comando (dopo il rilascio del pulsante)."""
        self.comando_inviato = False

    def _aggiorna_pulsante(self, pulsante, premuto, adesso, azione):
        era_armato = pulsante.armato
        era_in_pressione = pulsante.in_pressione
        era_consumata = pulsante.consumata
        scattato = pulsante.aggiorna(premuto, adesso)

        if premuto and not pulsante.armato and not self._avvisato[pulsante.nome]:
            self._avvisato[pulsante.nome] = True
            self.scrivi("Pulsante %s premuto prima di essere pronto (tenuto "
                        "all'avvio o filo in corto?): ignorato finché non resta "
                        "rilasciato per %.1f s." % (pulsante.nome,
                                                   pulsante.armamento))
        if pulsante.armato and not era_armato:
            self.scrivi("Pulsante %s pronto." % pulsante.nome)
        if pulsante.in_pressione and not era_in_pressione:
            self.scrivi("Pulsante %s premuto: tenerlo premuto %.0f s per il %s."
                        % (pulsante.nome, self.durata, azione))
        if era_in_pressione and not pulsante.in_pressione:
            if era_consumata:
                self.scrivi("Pulsante %s rilasciato." % pulsante.nome)
            else:
                self.scrivi("Pulsante %s rilasciato prima di %.0f s: nessun "
                            "comando." % (pulsante.nome, self.durata))
        return scattato

    def aggiorna(self, rosso_premuto, giallo_premuto, adesso):
        rosso_pronto = self._aggiorna_pulsante(
            self.rosso, rosso_premuto, adesso, DESCRIZIONE_COMANDO[SPEGNI])
        giallo_pronto = self._aggiorna_pulsante(
            self.giallo, giallo_premuto, adesso, DESCRIZIONE_COMANDO[RIAVVIA])

        if rosso_premuto and giallo_premuto and not self.bloccato:
            self.bloccato = True
            self.scrivi("ROSSO e GIALLO premuti insieme: nessun comando finché "
                        "non vengono rilasciati entrambi.")
        if self.bloccato:
            self.rosso.annulla()
            self.giallo.annulla()
            if not rosso_premuto and not giallo_premuto:
                self.bloccato = False
                self.scrivi("Pulsanti rilasciati entrambi: di nuovo in ascolto.")
            return None

        comando = None
        if rosso_pronto:
            comando = SPEGNI
        elif giallo_pronto:
            comando = RIAVVIA
        if comando is None:
            return None
        if self.comando_inviato:
            self.scrivi("Comando già inviato: ignoro il pulsante %s."
                        % ("ROSSO" if comando == SPEGNI else "GIALLO"))
            return None
        self.comando_inviato = True
        return comando


# ---------------------------------------------------------------------------
# Esecuzione dei comandi
# ---------------------------------------------------------------------------
def esegui_comando_sistema(comando):
    """Lancia il comando. Restituisce (riuscito, descrizione_errore)."""
    try:
        risultato = subprocess.run(comando, stdout=subprocess.PIPE,
                                   stderr=subprocess.STDOUT,
                                   universal_newlines=True, timeout=30)
    except (OSError, subprocess.SubprocessError) as errore:
        return False, str(errore)
    if risultato.returncode != 0:
        uscita = (risultato.stdout or "").strip()
        return False, "codice di uscita %d%s" % (
            risultato.returncode, (": " + uscita) if uscita else "")
    return True, ""


class Servizio(object):
    """Collega la lettura dei GPIO, il Controllore e i comandi."""

    def __init__(self, leggi, prova=False, esegui=esegui_comando_sistema,
                 scrivi=scrivi_log, orologio=time.monotonic, dormi=time.sleep,
                 durata=DURATA_PRESSIONE):
        # leggi() -> (livello_rosso, livello_giallo); True = livello alto
        self.leggi = leggi
        self.prova = prova
        self.esegui = esegui
        self.scrivi = scrivi
        self.orologio = orologio
        self.dormi = dormi
        self.controllore = Controllore(durata, scrivi)

    def passo(self, adesso):
        livello_rosso, livello_giallo = self.leggi()
        # pulsante verso GND con pull-up: premuto = livello basso (0)
        comando = self.controllore.aggiorna(not livello_rosso,
                                            not livello_giallo, adesso)
        if comando is not None:
            self._esegui(comando)
        return comando

    def _esegui(self, comando):
        if self.prova:
            self.scrivi(PROVA_TESTO[comando])
            self.controllore.riattiva()
            return
        riga = " ".join(COMANDI[comando])
        self.scrivi("Comando inviato (%s): %s"
                    % (DESCRIZIONE_COMANDO[comando], riga))
        riuscito, errore = self.esegui(COMANDI[comando])
        if riuscito:
            self.scrivi("Comando accettato: %s in corso."
                        % DESCRIZIONE_COMANDO[comando])
        else:
            self.scrivi("ERRORE: il comando '%s' non è riuscito (%s). "
                        "Torno in ascolto." % (riga, errore))
            self.controllore.riattiva()

    def gira(self, fermati):
        """Ciclo di lettura ogni PERIODO_LETTURA finche' fermati() e' False."""
        prossimo = self.orologio()
        while not fermati():
            self.passo(self.orologio())
            prossimo += PERIODO_LETTURA
            attesa = prossimo - self.orologio()
            if attesa > 0:
                self.dormi(attesa)
            else:
                prossimo = self.orologio()   # in ritardo: riparte da adesso


# ---------------------------------------------------------------------------
# GPIO character device, uAPI v2 (linux/gpio.h)
# ---------------------------------------------------------------------------
class ErroreGPIO(Exception):
    pass


_IOC_WRITE = 1
_IOC_READ = 2


def _ioc(direzione, tipo, numero, dimensione):
    return (direzione << 30) | (dimensione << 16) | (tipo << 8) | numero


GPIO_MAX_NAME_SIZE = 32
GPIO_V2_LINES_MAX = 64
GPIO_V2_LINE_NUM_ATTRS_MAX = 10

# struct gpiochip_info { char name[32]; char label[32]; __u32 lines; }
DIM_CHIPINFO = GPIO_MAX_NAME_SIZE * 2 + 4                             # 68
# struct gpio_v2_line_config { u64 flags; u32 num_attrs; u32 padding[5];
#     struct gpio_v2_line_config_attribute attrs[10]; }  (attributo: 24 byte)
DIM_LINE_CONFIG = 8 + 4 + 5 * 4 + GPIO_V2_LINE_NUM_ATTRS_MAX * 24     # 272
# struct gpio_v2_line_request { u32 offsets[64]; char consumer[32];
#     struct gpio_v2_line_config config; u32 num_lines;
#     u32 event_buffer_size; u32 padding[5]; s32 fd; }
OFF_CONSUMER = GPIO_V2_LINES_MAX * 4                                  # 256
OFF_CONFIG = OFF_CONSUMER + GPIO_MAX_NAME_SIZE                        # 288
OFF_NUM_LINES = OFF_CONFIG + DIM_LINE_CONFIG                          # 560
OFF_EVENT_BUFFER = OFF_NUM_LINES + 4                                  # 564
OFF_FD = OFF_EVENT_BUFFER + 4 + 5 * 4                                 # 588
DIM_LINE_REQUEST = OFF_FD + 4                                         # 592
# struct gpio_v2_line_values { u64 bits; u64 mask; }
DIM_LINE_VALUES = 16

GPIO_GET_CHIPINFO_IOCTL = _ioc(_IOC_READ, 0xB4, 0x01, DIM_CHIPINFO)
GPIO_V2_GET_LINE_IOCTL = _ioc(_IOC_READ | _IOC_WRITE, 0xB4, 0x07,
                              DIM_LINE_REQUEST)
GPIO_V2_LINE_GET_VALUES_IOCTL = _ioc(_IOC_READ | _IOC_WRITE, 0xB4, 0x0E,
                                     DIM_LINE_VALUES)

GPIO_V2_LINE_FLAG_INPUT = 1 << 2
GPIO_V2_LINE_FLAG_BIAS_PULL_UP = 1 << 8


def prepara_richiesta_linee(linee, consumatore=CONSUMATORE):
    """Costruisce la struct gpio_v2_line_request: ingressi con pull-up."""
    if not 0 < len(linee) <= GPIO_V2_LINES_MAX:
        raise ValueError("numero di linee non valido")
    richiesta = bytearray(DIM_LINE_REQUEST)
    struct.pack_into("=%dI" % len(linee), richiesta, 0, *linee)
    nome = consumatore.encode("ascii")[:GPIO_MAX_NAME_SIZE - 1]
    richiesta[OFF_CONSUMER:OFF_CONSUMER + len(nome)] = nome
    struct.pack_into("=QI", richiesta, OFF_CONFIG,
                     GPIO_V2_LINE_FLAG_INPUT | GPIO_V2_LINE_FLAG_BIAS_PULL_UP,
                     0)
    struct.pack_into("=II", richiesta, OFF_NUM_LINES, len(linee), 0)
    return richiesta


def _testo_c(dati):
    return bytes(dati).split(b"\0", 1)[0].decode("ascii", "replace")


def leggi_info_chip(fd):
    """Restituisce (nome, etichetta, numero_linee) del chip GPIO aperto."""
    import fcntl
    info = bytearray(DIM_CHIPINFO)
    fcntl.ioctl(fd, GPIO_GET_CHIPINFO_IOCTL, info, True)
    nome = _testo_c(info[0:GPIO_MAX_NAME_SIZE])
    etichetta = _testo_c(info[GPIO_MAX_NAME_SIZE:2 * GPIO_MAX_NAME_SIZE])
    numero_linee = struct.unpack_from("=I", info, 2 * GPIO_MAX_NAME_SIZE)[0]
    return nome, etichetta, numero_linee


def _numero_chip(percorso):
    trovato = re.search(r"(\d+)$", percorso)
    return int(trovato.group(1)) if trovato else 0


def trova_chip(prefisso=PREFISSO_CHIP):
    """Cerca il /dev/gpiochipN con etichetta che comincia con il prefisso.

    Restituisce (percorso, fd_aperto, etichetta, numero_linee).
    """
    percorsi = sorted(glob.glob("/dev/gpiochip*"), key=_numero_chip)
    if not percorsi:
        raise ErroreGPIO("nessun /dev/gpiochip* trovato: il kernel non "
                         "offre il character device GPIO.")
    permesso_negato = False
    viste = []
    for percorso in percorsi:
        try:
            fd = os.open(percorso, os.O_RDWR | getattr(os, "O_CLOEXEC", 0))
        except OSError as errore:
            if errore.errno in (errno.EACCES, errno.EPERM):
                permesso_negato = True
            continue
        try:
            nome, etichetta, numero_linee = leggi_info_chip(fd)
        except OSError:
            os.close(fd)
            continue
        viste.append("%s=%s" % (percorso, etichetta))
        if etichetta.startswith(prefisso):
            return percorso, fd, etichetta, numero_linee
        os.close(fd)
    if permesso_negato and not viste:
        raise ErroreGPIO("permesso negato su /dev/gpiochip*: lanciare con "
                         "sudo (il servizio gira come root).")
    raise ErroreGPIO("chip GPIO '%s...' non trovato (chip visti: %s)."
                     % (prefisso, ", ".join(viste) or "nessuno leggibile"))


class LineeGPIO(object):
    """Linee GPIO in ingresso con pull-up, lette con la uAPI v2."""

    def __init__(self, gpio, consumatore=CONSUMATORE):
        import fcntl
        self._fcntl = fcntl
        self.gpio = list(gpio)
        self.fd_linee = None
        self.percorso, fd_chip, self.etichetta, numero_linee = trova_chip()
        try:
            for numero in self.gpio:
                if numero >= numero_linee:
                    raise ErroreGPIO("il chip %s ha solo %d linee: GPIO%d "
                                     "non esiste." % (self.percorso,
                                                      numero_linee, numero))
            richiesta = prepara_richiesta_linee(self.gpio, consumatore)
            try:
                fcntl.ioctl(fd_chip, GPIO_V2_GET_LINE_IOCTL, richiesta, True)
            except OSError as errore:
                elenco = ", ".join("GPIO%d" % n for n in self.gpio)
                if errore.errno == errno.EBUSY:
                    raise ErroreGPIO(
                        "%s occupati da un altro programma (EBUSY). "
                        "Controlla che il servizio pulsanti-volumio non sia "
                        "già attivo (sudo systemctl stop pulsanti-volumio) e "
                        "che nel plugin GPIO Buttons di Volumio non siano "
                        "assegnati GPIO12 e GPIO13." % elenco)
                if errore.errno in (errno.ENOTTY, errno.EINVAL):
                    raise ErroreGPIO(
                        "richiesta di %s rifiutata (%s): il kernel deve "
                        "essere 5.10 o successivo (uAPI GPIO v2)."
                        % (elenco, errore))
                raise ErroreGPIO("richiesta di %s non riuscita: %s"
                                 % (elenco, errore))
            self.fd_linee = struct.unpack_from("=i", richiesta, OFF_FD)[0]
            if self.fd_linee < 0:
                self.fd_linee = None
                raise ErroreGPIO("il kernel non ha restituito il file "
                                 "descriptor delle linee.")
        finally:
            os.close(fd_chip)   # il file descriptor delle linee resta aperto

    def leggi(self):
        """Restituisce una lista di bool: True = livello alto (rilasciato)."""
        if self.fd_linee is None:
            raise OSError(errno.EBADF, "linee GPIO già chiuse")
        valori = bytearray(DIM_LINE_VALUES)
        maschera = (1 << len(self.gpio)) - 1
        struct.pack_into("=QQ", valori, 0, 0, maschera)
        self._fcntl.ioctl(self.fd_linee, GPIO_V2_LINE_GET_VALUES_IOCTL,
                          valori, True)
        bit = struct.unpack_from("=Q", valori, 0)[0]
        return [bool((bit >> indice) & 1) for indice in range(len(self.gpio))]

    def chiudi(self):
        if self.fd_linee is not None:
            try:
                os.close(self.fd_linee)
            finally:
                self.fd_linee = None

    def __enter__(self):
        return self

    def __exit__(self, *dettagli):
        self.chiudi()


# ---------------------------------------------------------------------------
# Programma principale
# ---------------------------------------------------------------------------
def _stdout_utf8():
    for flusso in (sys.stdout, sys.stderr):
        if hasattr(flusso, "reconfigure"):
            try:
                flusso.reconfigure(encoding="utf-8", errors="replace")
            except (ValueError, OSError):
                pass


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Pulsanti ROSSO (spegnimento, GPIO12) e GIALLO "
                    "(riavvio, GPIO13) per Volumio.")
    parser.add_argument("--prova", action="store_true",
                        help="non spegne e non riavvia: scrive soltanto "
                             "cosa avrebbe fatto")
    argomenti = parser.parse_args(argv)
    _stdout_utf8()

    scrivi_log("Avvio pulsanti_volumio%s: ROSSO GPIO%d (pin 32) = "
               "spegnimento, GIALLO GPIO%d (pin 33) = riavvio, tenere premuto "
               "%.0f s." % (" in MODALITÀ PROVA" if argomenti.prova else "",
                            GPIO_ROSSO, GPIO_GIALLO, DURATA_PRESSIONE))

    stato = {"fermati": False}

    def gestore_sigterm(numero, quadro):
        stato["fermati"] = True

    signal.signal(signal.SIGTERM, gestore_sigterm)

    try:
        linee = LineeGPIO([GPIO_ROSSO, GPIO_GIALLO])
    except ErroreGPIO as errore:
        scrivi_log("ERRORE: %s" % errore)
        scrivi_log("Uscita con codice 1.")
        return 1

    scrivi_log("GPIO aperti su %s (%s), lettura ogni %d ms. In ascolto."
               % (linee.percorso, linee.etichetta,
                  int(round(PERIODO_LETTURA * 1000))))
    if argomenti.prova:
        scrivi_log("Prova: tieni premuto un pulsante 2 s; Ctrl+C per uscire.")

    codice = 0
    try:
        servizio = Servizio(lambda: linee.leggi(), prova=argomenti.prova)
        servizio.gira(lambda: stato["fermati"])
        scrivi_log("Ricevuto SIGTERM: chiusura.")
    except KeyboardInterrupt:
        scrivi_log("Interrotto da tastiera: chiusura.")
    except OSError as errore:
        scrivi_log("ERRORE nella lettura dei GPIO: %s" % errore)
        codice = 1
    finally:
        linee.chiudi()
        scrivi_log("GPIO chiusi. Fine pulsanti_volumio.")
    return codice


if __name__ == "__main__":
    sys.exit(main())
