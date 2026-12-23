#!/bin/bash
# installa.sh - installa (o rimuove) il servizio dei pulsanti ROSSO e GIALLO
# del lettore volumio_zk_mt21.
#
#   sudo bash installa.sh            installa / reinstalla (rilanciabile)
#   sudo bash installa.sh --rimuovi  toglie servizio, programma e la riga
#                                    aggiunta in /boot/userconfig.txt
#
# Da lanciare dalla cartella che contiene pulsanti_volumio.py e
# pulsanti-volumio.service (es. /home/volumio/pulsanti).

set -e

NOME_SERVIZIO="pulsanti-volumio"
PROGRAMMA="/usr/local/bin/pulsanti_volumio.py"
SERVIZIO="/etc/systemd/system/${NOME_SERVIZIO}.service"
USERCONFIG="/boot/userconfig.txt"
CONFIG="/boot/config.txt"
COPIA_SICUREZZA="/boot/userconfig.txt.prima_dei_pulsanti"
RIGA="gpio=12,13=ip,pu"
REGEX_RIGA='^gpio=12,13=ip,pu'$'\r''?$'

CARTELLA="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BOOT_RIMONTATO=0

errore() {
    echo "ERRORE: $*" >&2
    exit 1
}

boot_in_scrittura() {
    # Se /boot e' montato in sola lettura lo rimonta in scrittura.
    if mountpoint -q /boot; then
        local opzioni
        opzioni="$(findmnt -n -o OPTIONS /boot 2>/dev/null || true)"
        case ",${opzioni}," in
            *,ro,*)
                echo "/boot e' in sola lettura: lo rimonto in scrittura."
                mount -o remount,rw /boot
                BOOT_RIMONTATO=1
                ;;
        esac
    fi
}

boot_come_prima() {
    if [ "$BOOT_RIMONTATO" = "1" ]; then
        sync
        if mount -o remount,ro /boot; then
            echo "/boot rimontato in sola lettura come prima."
        else
            echo "ATTENZIONE: non riesco a rimontare /boot in sola lettura." >&2
        fi
        BOOT_RIMONTATO=0
    fi
}
trap boot_come_prima EXIT

riga_presente() {
    [ -f "$USERCONFIG" ] && grep -qE "$REGEX_RIGA" "$USERCONFIG"
}

aggiungi_riga() {
    if riga_presente; then
        echo "La riga '$RIGA' c'e' gia' in $USERCONFIG: non la tocco."
        return
    fi
    if [ ! -d /boot ]; then
        echo "ATTENZIONE: /boot non esiste: salto la riga di userconfig.txt." >&2
        return
    fi
    boot_in_scrittura
    if [ -f "$USERCONFIG" ]; then
        cp "$USERCONFIG" "$COPIA_SICUREZZA"
        echo "Copia di sicurezza: $COPIA_SICUREZZA"
        # se il file non finisce con un a capo, lo aggiungo prima della riga
        if [ -s "$USERCONFIG" ] && [ -n "$(tail -c 1 "$USERCONFIG")" ]; then
            printf '\n' >> "$USERCONFIG"
        fi
    else
        echo "$USERCONFIG non c'e': lo creo."
    fi
    printf '%s\n' "$RIGA" >> "$USERCONFIG"
    sync
    echo "Aggiunta a $USERCONFIG la riga: $RIGA"
    if [ -f "$CONFIG" ] && ! grep -qE '^[[:space:]]*include[[:space:]]+userconfig\.txt' "$CONFIG"; then
        echo "ATTENZIONE: $CONFIG non contiene 'include userconfig.txt':" >&2
        echo "  il pull-up dall'accensione non vale, ma il servizio lo imposta comunque all'avvio." >&2
    fi
    boot_come_prima
}

togli_riga() {
    if ! riga_presente; then
        echo "In $USERCONFIG la riga '$RIGA' non c'e': niente da togliere."
        return
    fi
    boot_in_scrittura
    cp "$USERCONFIG" "$COPIA_SICUREZZA"
    echo "Copia di sicurezza: $COPIA_SICUREZZA"
    sed -i -E "/${REGEX_RIGA}/d" "$USERCONFIG"
    sync
    echo "Tolta da $USERCONFIG la riga: $RIGA"
    boot_come_prima
}

installa() {
    [ -f "$CARTELLA/pulsanti_volumio.py" ] || errore "manca $CARTELLA/pulsanti_volumio.py"
    [ -f "$CARTELLA/${NOME_SERVIZIO}.service" ] || errore "manca $CARTELLA/${NOME_SERVIZIO}.service"
    [ -x /usr/bin/python3 ] || errore "/usr/bin/python3 non trovato"
    /usr/bin/python3 -c 'import ast, sys; ast.parse(open(sys.argv[1], encoding="utf-8").read())' \
        "$CARTELLA/pulsanti_volumio.py" || errore "pulsanti_volumio.py non e' valido per questo Python"

    echo "== Copia dei file =="
    # tr toglie eventuali \r (file passati da Windows)
    tr -d '\r' < "$CARTELLA/pulsanti_volumio.py" > "$PROGRAMMA.nuovo"
    chmod 755 "$PROGRAMMA.nuovo"
    mv -f "$PROGRAMMA.nuovo" "$PROGRAMMA"
    echo "Copiato $PROGRAMMA"
    tr -d '\r' < "$CARTELLA/${NOME_SERVIZIO}.service" > "$SERVIZIO.nuovo"
    chmod 644 "$SERVIZIO.nuovo"
    mv -f "$SERVIZIO.nuovo" "$SERVIZIO"
    echo "Copiato $SERVIZIO"

    echo "== Pull-up dall'accensione =="
    aggiungi_riga

    echo "== Servizio =="
    systemctl daemon-reload
    systemctl enable "$NOME_SERVIZIO"
    systemctl restart "$NOME_SERVIZIO"
    sleep 2
    systemctl --no-pager status "$NOME_SERVIZIO" || true
    echo
    echo "== Ultimi messaggi del servizio =="
    journalctl -u "$NOME_SERVIZIO" -n 15 --no-pager || true
    echo
    if systemctl is-active --quiet "$NOME_SERVIZIO"; then
        echo "Installazione finita: servizio attivo."
    else
        echo "ATTENZIONE: il servizio non risulta attivo: guarda i messaggi qui sopra." >&2
    fi
    echo "Riavvia il Raspberry una volta perche' la riga di $USERCONFIG valga dall'accensione."
}

rimuovi() {
    echo "== Rimozione del servizio =="
    if [ -f "$SERVIZIO" ] || systemctl list-unit-files "${NOME_SERVIZIO}.service" 2>/dev/null | grep -q "$NOME_SERVIZIO"; then
        systemctl disable --now "$NOME_SERVIZIO" 2>/dev/null || true
    fi
    rm -f "$SERVIZIO" "$PROGRAMMA"
    echo "Tolti $SERVIZIO e $PROGRAMMA (se c'erano)."
    systemctl daemon-reload
    systemctl reset-failed "$NOME_SERVIZIO" 2>/dev/null || true

    echo "== Riga di $USERCONFIG =="
    togli_riga
    echo
    echo "Rimozione finita. Riavvia il Raspberry perche' valga anche per /boot/userconfig.txt."
}

[ "$(id -u)" -eq 0 ] || errore "lancialo con sudo: sudo bash installa.sh $*"

case "${1:-}" in
    "")
        installa
        ;;
    --rimuovi)
        rimuovi
        ;;
    *)
        echo "Uso: sudo bash installa.sh [--rimuovi]" >&2
        exit 2
        ;;
esac
