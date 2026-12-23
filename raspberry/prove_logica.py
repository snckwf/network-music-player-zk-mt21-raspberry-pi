#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
prove_logica.py - prove (unittest) della logica dei pulsanti, con tempi
simulati, senza hardware. Funziona anche su Windows:

    python prove_logica.py
"""

import os
import struct
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pulsanti_volumio as pv  # noqa: E402


class Simulatore(object):
    """Fa scorrere il tempo a passi fissi e raccoglie comandi e messaggi."""

    def __init__(self, passo_ms=50, durata=2.0):
        self.passo_ms = passo_ms
        self.k = 0
        self.messaggi = []
        self.comandi = []
        self.ctrl = pv.Controllore(durata, scrivi=self.messaggi.append)

    @property
    def t(self):
        return self.k * self.passo_ms / 1000.0

    def tieni(self, secondi, rosso=False, giallo=False):
        """Letture per 'secondi' con lo stato dato (prima lettura subito)."""
        letture = int(round(secondi * 1000.0 / self.passo_ms))
        for _ in range(letture):
            comando = self.ctrl.aggiorna(rosso, giallo, self.t)
            if comando is not None:
                self.comandi.append((self.t, comando))
            self.k += 1

    def arma(self):
        self.tieni(0.25)        # rilasciati 0,25 s: pulsanti pronti

    def solo_comandi(self):
        return [c for _, c in self.comandi]


class ProvePulsante(unittest.TestCase):
    """Classe Pulsante con tempi espliciti."""

    def pulsante_armato(self):
        p = pv.Pulsante("ROSSO", 2.0)
        self.assertFalse(p.aggiorna(False, 0.0))
        self.assertFalse(p.aggiorna(False, 0.2))
        self.assertTrue(p.armato)
        return p

    def test_non_armato_all_avvio(self):
        p = pv.Pulsante("ROSSO", 2.0)
        self.assertFalse(p.armato)
        self.assertFalse(p.aggiorna(False, 0.0))
        self.assertFalse(p.aggiorna(False, 0.15))
        self.assertFalse(p.armato)          # 0,15 s non bastano
        self.assertFalse(p.aggiorna(False, 0.2))
        self.assertTrue(p.armato)

    def test_due_secondi_esatti(self):
        p = self.pulsante_armato()
        self.assertFalse(p.aggiorna(True, 1.0))
        self.assertFalse(p.aggiorna(True, 2.9))
        self.assertFalse(p.aggiorna(True, 2.999))
        self.assertTrue(p.aggiorna(True, 3.0))
        self.assertFalse(p.aggiorna(True, 3.05))   # una sola volta
        self.assertFalse(p.aggiorna(True, 10.0))

    def test_rilascio_corto_non_azzera(self):
        p = self.pulsante_armato()
        p.aggiorna(True, 1.0)
        p.aggiorna(False, 2.0)
        p.aggiorna(False, 2.04)             # rilascio di 40 ms
        self.assertTrue(p.in_pressione)
        self.assertTrue(p.aggiorna(True, 3.0))

    def test_rilascio_di_50_ms_azzera(self):
        p = self.pulsante_armato()
        p.aggiorna(True, 1.0)
        p.aggiorna(False, 2.0)
        p.aggiorna(False, 2.05)             # rilascio di 50 ms
        self.assertFalse(p.in_pressione)
        self.assertFalse(p.aggiorna(True, 3.0))
        self.assertFalse(p.aggiorna(True, 4.95))
        self.assertTrue(p.aggiorna(True, 5.0))

    def test_tempo_premuto(self):
        p = self.pulsante_armato()
        self.assertEqual(p.tempo_premuto(1.0), 0.0)
        p.aggiorna(True, 1.0)
        self.assertAlmostEqual(p.tempo_premuto(1.5), 0.5)


class ProveControllore(unittest.TestCase):
    """Regole complete con letture simulate ogni 50 ms."""

    def test_tocco_breve(self):
        s = Simulatore()
        s.arma()
        s.tieni(0.3, rosso=True)
        s.tieni(1.0)
        s.tieni(0.1, giallo=True)
        s.tieni(1.0)
        self.assertEqual(s.comandi, [])

    def test_uno_virgola_nove_secondi(self):
        s = Simulatore()
        s.arma()
        s.tieni(1.9, rosso=True)
        s.tieni(1.0)
        s.tieni(1.95, giallo=True)          # ultima lettura premuta a 1,90 s
        s.tieni(1.0)
        self.assertEqual(s.comandi, [])
        self.assertTrue(any("prima di 2 s" in m for m in s.messaggi))

    def test_due_secondi_rosso_spegne(self):
        s = Simulatore()
        s.arma()
        inizio = s.t
        s.tieni(2.05, rosso=True)           # letture fino a 2,00 s
        self.assertEqual(s.solo_comandi(), [pv.SPEGNI])
        self.assertAlmostEqual(s.comandi[0][0] - inizio, 2.0)

    def test_due_secondi_giallo_riavvia(self):
        s = Simulatore()
        s.arma()
        s.tieni(2.05, giallo=True)
        self.assertEqual(s.solo_comandi(), [pv.RIAVVIA])

    def test_tenuto_all_avvio(self):
        s = Simulatore()
        s.tieni(5.0, rosso=True)            # premuto dall'accensione
        self.assertEqual(s.comandi, [])
        self.assertTrue(any("prima di essere pronto" in m for m in s.messaggi))
        s.tieni(0.15)                       # rilascio troppo corto
        s.tieni(3.0, rosso=True)
        self.assertEqual(s.comandi, [])
        self.assertFalse(s.ctrl.rosso.armato)
        s.tieni(0.25)                       # ora resta rilasciato 0,2 s
        self.assertTrue(s.ctrl.rosso.armato)
        s.tieni(2.05, rosso=True)
        self.assertEqual(s.solo_comandi(), [pv.SPEGNI])

    def test_filo_in_corto(self):
        s = Simulatore()
        s.tieni(60.0, giallo=True)          # sempre a massa
        self.assertEqual(s.comandi, [])

    def test_rimbalzi_brevi_non_azzerano(self):
        s = Simulatore(passo_ms=10)
        s.arma()
        inizio = s.t
        for _ in range(4):                  # 0,5 s premuto + 40 ms di rimbalzo
            s.tieni(0.46, rosso=True)
            s.tieni(0.04)
        s.tieni(0.2, rosso=True)
        self.assertEqual(s.solo_comandi(), [pv.SPEGNI])
        self.assertAlmostEqual(s.comandi[0][0] - inizio, 2.0)

    def test_rimbalzo_con_lettura_a_50_ms(self):
        s = Simulatore()
        s.arma()
        s.tieni(1.0, rosso=True)
        s.tieni(0.05)                       # una sola lettura rilasciata
        s.tieni(1.0, rosso=True)
        self.assertEqual(s.solo_comandi(), [pv.SPEGNI])

    def test_rilascio_lungo_azzera(self):
        s = Simulatore(passo_ms=10)
        s.arma()
        s.tieni(1.5, rosso=True)
        s.tieni(0.06)                       # rilascio di 50 ms misurati
        s.tieni(1.9, rosso=True)
        self.assertEqual(s.comandi, [])
        s.tieni(0.2, rosso=True)            # ora la nuova pressione arriva a 2 s
        self.assertEqual(s.solo_comandi(), [pv.SPEGNI])

    def test_tenuto_a_lungo_un_solo_comando(self):
        s = Simulatore()
        s.arma()
        s.tieni(10.0, rosso=True)
        self.assertEqual(s.solo_comandi(), [pv.SPEGNI])

    def test_rilascio_e_nuova_pressione(self):
        s = Simulatore()
        s.arma()
        s.tieni(3.0, rosso=True)
        self.assertEqual(s.solo_comandi(), [pv.SPEGNI])
        s.ctrl.riattiva()                   # come in --prova
        s.tieni(3.0, rosso=True)            # stessa pressione: niente
        self.assertEqual(s.solo_comandi(), [pv.SPEGNI])
        s.tieni(0.1)
        s.tieni(2.05, rosso=True)
        self.assertEqual(s.solo_comandi(), [pv.SPEGNI, pv.SPEGNI])
        s.ctrl.riattiva()
        s.tieni(0.1)
        s.tieni(2.05, giallo=True)
        self.assertEqual(s.solo_comandi(), [pv.SPEGNI, pv.SPEGNI, pv.RIAVVIA])

    def test_un_solo_comando(self):
        s = Simulatore()
        s.arma()
        s.tieni(2.05, rosso=True)
        s.tieni(0.5)
        s.tieni(2.5, giallo=True)
        s.tieni(0.5)
        s.tieni(2.5, rosso=True)
        self.assertEqual(s.solo_comandi(), [pv.SPEGNI])
        self.assertTrue(any("già inviato" in m for m in s.messaggi))

    def test_due_tasti_insieme(self):
        s = Simulatore()
        s.arma()
        s.tieni(5.0, rosso=True, giallo=True)
        self.assertEqual(s.comandi, [])
        self.assertTrue(s.ctrl.bloccato)
        s.tieni(0.1)
        self.assertFalse(s.ctrl.bloccato)
        s.tieni(2.05, giallo=True)          # dopo il rilascio si riparte
        self.assertEqual(s.solo_comandi(), [pv.RIAVVIA])

    def test_secondo_tasto_durante_la_pressione(self):
        s = Simulatore()
        s.arma()
        s.tieni(1.5, rosso=True)
        s.tieni(0.2, rosso=True, giallo=True)
        s.tieni(3.0, rosso=True)            # giallo lasciato, rosso tenuto
        self.assertEqual(s.comandi, [])
        self.assertTrue(s.ctrl.bloccato)    # finche' non sono liberi entrambi
        s.tieni(3.0, giallo=True)
        self.assertEqual(s.comandi, [])
        s.tieni(0.1)
        self.assertFalse(s.ctrl.bloccato)
        s.tieni(2.05, rosso=True)
        self.assertEqual(s.solo_comandi(), [pv.SPEGNI])

    def test_due_tasti_nello_stesso_istante_dei_2_s(self):
        s = Simulatore()
        s.arma()
        s.tieni(1.95, rosso=True)           # ultima lettura a 1,90 s
        s.tieni(1.0, rosso=True, giallo=True)   # a 2,00 s arriva anche giallo
        self.assertEqual(s.comandi, [])

    def test_messaggi(self):
        s = Simulatore()
        s.arma()
        s.tieni(2.05, rosso=True)
        s.tieni(0.1)
        testo = "\n".join(s.messaggi)
        self.assertIn("Pulsante ROSSO pronto.", testo)
        self.assertIn("Pulsante GIALLO pronto.", testo)
        self.assertIn("Pulsante ROSSO premuto", testo)
        self.assertIn("Pulsante ROSSO rilasciato.", testo)


class LetturaFinta(object):
    """Livelli dei GPIO decisi dalla prova (True = alto = rilasciato)."""

    def __init__(self):
        self.rosso_premuto = False
        self.giallo_premuto = False

    def __call__(self):
        return (not self.rosso_premuto, not self.giallo_premuto)


class ProveServizio(unittest.TestCase):
    """Servizio con GPIO e comandi finti."""

    def crea(self, prova=False, riuscite=None):
        self.lettura = LetturaFinta()
        self.messaggi = []
        self.eseguiti = []
        risposte = list(riuscite or [])

        def esegui(comando):
            self.eseguiti.append(list(comando))
            if risposte:
                return risposte.pop(0)
            return True, ""

        self.servizio = pv.Servizio(self.lettura, prova=prova, esegui=esegui,
                                    scrivi=self.messaggi.append)
        self.k = 0

    def scorri(self, secondi, rosso=False, giallo=False):
        self.lettura.rosso_premuto = rosso
        self.lettura.giallo_premuto = giallo
        for _ in range(int(round(secondi * 20))):
            self.servizio.passo(self.k * 0.05)
            self.k += 1

    def test_livello_basso_e_premuto(self):
        self.crea()
        self.scorri(0.25)
        self.scorri(2.05, rosso=True)
        self.assertEqual(self.eseguiti, [["/sbin/shutdown", "-h", "now"]])
        self.assertTrue(any(m.startswith("Comando inviato") for m in self.messaggi))

    def test_riavvio(self):
        self.crea()
        self.scorri(0.25)
        self.scorri(2.05, giallo=True)
        self.assertEqual(self.eseguiti, [["/sbin/shutdown", "-r", "now"]])

    def test_dopo_un_comando_niente_altro(self):
        self.crea()
        self.scorri(0.25)
        self.scorri(2.05, rosso=True)
        self.scorri(0.5)
        self.scorri(3.0, giallo=True)
        self.scorri(0.5)
        self.scorri(3.0, rosso=True)
        self.assertEqual(len(self.eseguiti), 1)

    def test_modalita_prova(self):
        self.crea(prova=True)
        self.scorri(0.25)
        self.scorri(2.05, rosso=True)
        self.scorri(3.0, rosso=True)        # tenuto: niente di nuovo
        self.scorri(0.3)
        self.scorri(2.05, giallo=True)
        self.scorri(0.3)
        self.scorri(2.05, rosso=True)
        self.assertEqual(self.eseguiti, [])
        prove = [m for m in self.messaggi if m.startswith("PROVA:")]
        self.assertEqual(len(prove), 3)
        self.assertIn("PROVA: avrei spento", prove[0])
        self.assertIn("PROVA: avrei riavviato", prove[1])
        self.assertIn("PROVA: avrei spento", prove[2])

    def test_comando_fallito_torna_in_ascolto(self):
        self.crea(riuscite=[(False, "codice di uscita 1")])
        self.scorri(0.25)
        self.scorri(2.05, rosso=True)
        self.assertTrue(any(m.startswith("ERRORE") for m in self.messaggi))
        self.scorri(0.3)
        self.scorri(2.05, rosso=True)
        self.assertEqual(len(self.eseguiti), 2)
        self.scorri(0.3)
        self.scorri(2.05, giallo=True)      # il secondo e' riuscito: basta
        self.assertEqual(len(self.eseguiti), 2)

    def test_ciclo_gira_e_si_ferma(self):
        self.crea(prova=True)
        orologio = {"t": 100.0}
        letture = {"n": 0}

        def adesso():
            return orologio["t"]

        def dormi(secondi):
            orologio["t"] += secondi

        def leggi():
            letture["n"] += 1
            return (letture["n"] <= 10, True)   # rosso premuto dopo 0,5 s

        servizio = pv.Servizio(leggi, prova=True, scrivi=self.messaggi.append,
                               orologio=adesso, dormi=dormi)
        servizio.gira(lambda: letture["n"] >= 60)
        self.assertEqual(letture["n"], 60)
        self.assertAlmostEqual(orologio["t"], 103.0)    # 60 letture x 50 ms
        self.assertTrue(any("PROVA: avrei spento" in m for m in self.messaggi))

    def test_esegui_comando_inesistente(self):
        riuscito, errore = pv.esegui_comando_sistema(
            ["/percorso/che/non/esiste/shutdown"])
        self.assertFalse(riuscito)
        self.assertTrue(errore)


class ProveStrutture(unittest.TestCase):
    """Numeri delle ioctl e struttura della richiesta (linux/gpio.h)."""

    def test_numeri_ioctl(self):
        self.assertEqual(pv.GPIO_GET_CHIPINFO_IOCTL, 0x8044B401)
        self.assertEqual(pv.GPIO_V2_GET_LINE_IOCTL, 0xC250B407)
        self.assertEqual(pv.GPIO_V2_LINE_GET_VALUES_IOCTL, 0xC010B40E)

    def test_dimensioni(self):
        self.assertEqual(pv.DIM_CHIPINFO, 68)
        self.assertEqual(pv.DIM_LINE_CONFIG, 272)
        self.assertEqual(pv.DIM_LINE_REQUEST, 592)
        self.assertEqual(pv.OFF_FD, 588)

    def test_richiesta(self):
        r = pv.prepara_richiesta_linee([12, 13], "pulsanti-volumio")
        self.assertEqual(len(r), 592)
        self.assertEqual(struct.unpack_from("=2I", r, 0), (12, 13))
        self.assertEqual(bytes(r[256:256 + 17]), b"pulsanti-volumio\0")
        flag, attributi = struct.unpack_from("=QI", r, 288)
        self.assertEqual(flag, (1 << 2) | (1 << 8))     # INPUT + PULL_UP
        self.assertEqual(attributi, 0)
        self.assertEqual(struct.unpack_from("=II", r, 560), (2, 0))
        self.assertEqual(struct.unpack_from("=i", r, 588), (0,))

    def test_import_senza_fcntl(self):
        # il modulo si importa anche dove fcntl non c'e' (Windows)
        self.assertTrue(hasattr(pv, "LineeGPIO"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
