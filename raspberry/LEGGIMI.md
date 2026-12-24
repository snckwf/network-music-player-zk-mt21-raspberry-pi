# Pulsanti ROSSO (spegnimento) e GIALLO (riavvio) – volumio_zk_mt21

**Verifica: programma provato in simulazione sul PC (32 prove superate). Prima di installarlo fai la prova a vuoto descritta sotto.**

Cosa fa:

- **ROSSO** tenuto premuto **2 secondi** → il Raspberry si spegne (`/sbin/shutdown -h now`, come fa Volumio).
- **GIALLO** tenuto premuto **2 secondi** → il Raspberry si riavvia (`/sbin/shutdown -r now`).
- Un tocco breve non fa niente.
- Un pulsante tenuto premuto all'accensione (o un filo in corto) non fa niente: il pulsante conta solo
  dopo essere stato visto rilasciato per almeno 0,2 s.
- ROSSO e GIALLO premuti insieme: non succede niente finché non li lasci tutti e due.
- Funziona anche se Volumio è bloccato (il servizio non dipende da Volumio).

File della cartella:

| File | A cosa serve |
|---|---|
| `pulsanti_volumio.py` | il programma (servizio) |
| `pulsanti-volumio.service` | il servizio di systemd |
| `installa.sh` | installa / reinstalla / rimuove |
| `prove_logica.py` | prove della logica senza hardware |
| `LEGGIMI.md` | questa guida |

---

## 1. Collegamenti

Ogni pulsante va tra il suo GPIO e GND (premuto = GPIO a massa). Nessuna resistenza: il pull-up è
quello interno del Raspberry.

| Pulsante | GPIO | Pin fisico |
|---|---|---|
| ROSSO (spegnimento) | GPIO12 | pin 32 |
| GIALLO (riavvio) | GPIO13 | pin 33 |
| GND comune ai due pulsanti | GND | pin 34 |

I pin 32, 33 e 34 sono vicini, in fondo al connettore a 40 pin (pin 33 nella fila dei dispari,
32 e 34 nella fila dei pari).

> **Attenzione:** nel plugin **GPIO Buttons** di Volumio **NON** assegnare GPIO12 e GPIO13.
> Se li usa il plugin, il servizio non può leggerli e scrive "occupati (EBUSY)".

---

## 2. Attivare SSH su Volumio

1. Dal PC apri il browser su **http://volumio.local/dev**
   (se non si apre, usa l'indirizzo IP del Raspberry: `http://IP_DEL_PI/dev`).
2. Alla voce **SSH** premi **ENABLE**.

---

## 3. Copiare la cartella sul Raspberry

Da **PowerShell** sul PC (la password la chiede `scp`: è quella dell'utente `volumio`):

```powershell
cd CARTELLA_CHE_CONTIENE_raspberry
scp -r raspberry volumio@volumio.local:/home/volumio/pulsanti
```

- La prima volta chiede se fidarsi del Raspberry: scrivi `yes`.
- Se `volumio.local` non risponde, metti l'indirizzo IP al posto di `volumio.local`.
- Se la cartella `/home/volumio/pulsanti` c'è già (copia vecchia), prima cancellala, altrimenti
  `scp` mette i file in `/home/volumio/pulsanti/raspberry`:

```powershell
ssh volumio@volumio.local "rm -rf /home/volumio/pulsanti"
scp -r raspberry volumio@volumio.local:/home/volumio/pulsanti
```

Poi entra nel Raspberry:

```powershell
ssh volumio@volumio.local
```

---

## 4. Prova senza spegnere (consigliata prima di installare)

Sul Raspberry (dopo `ssh`):

```bash
cd /home/volumio/pulsanti
python3 prove_logica.py
```

Deve finire con `OK` (sono le stesse prove fatte sul PC).

Se il servizio è **già installato**, fermalo prima, altrimenti i GPIO risultano occupati:

```bash
sudo systemctl stop pulsanti-volumio
```

Poi lancia la prova:

```bash
sudo python3 pulsanti_volumio.py --prova
```

Cosa provare e cosa deve comparire:

| Prova | Messaggio atteso |
|---|---|
| all'avvio | `GPIO aperti su /dev/gpiochip0 (pinctrl-bcm2711)...`, poi `Pulsante ROSSO pronto.` e `Pulsante GIALLO pronto.` |
| tocco breve del ROSSO | `Pulsante ROSSO premuto...` e `rilasciato prima di 2 s: nessun comando.` |
| ROSSO tenuto 2 s | `PROVA: avrei spento il Raspberry (/sbin/shutdown -h now)` |
| GIALLO tenuto 2 s | `PROVA: avrei riavviato il Raspberry (/sbin/shutdown -r now)` |
| ROSSO e GIALLO insieme | `ROSSO e GIALLO premuti insieme: nessun comando...` |

In prova il programma continua a funzionare: dopo aver lasciato il pulsante puoi riprovare.
Per uscire: **Ctrl+C**.

Se un pulsante non risponde mai o risulta sempre premuto, controlla i fili (GPIO giusto e GND).

---

## 5. Installare il servizio

```bash
cd /home/volumio/pulsanti
sudo bash installa.sh
```

Lo script:

- copia `pulsanti_volumio.py` in `/usr/local/bin/` e `pulsanti-volumio.service` in `/etc/systemd/system/`;
- aggiunge a `/boot/userconfig.txt` la riga `gpio=12,13=ip,pu` (solo se manca; prima fa la copia
  di sicurezza `/boot/userconfig.txt.prima_dei_pulsanti`);
- attiva e avvia il servizio e ne mostra lo stato.

Alla fine deve comparire `Installazione finita: servizio attivo.`
Si può rilanciare quante volte si vuole: non duplica niente.

---

## 6. Riavvio e prova finale

1. **Riavvia una volta** perché la riga di `/boot/userconfig.txt` valga dall'accensione
   (pull-up attivo da subito; senza, all'accensione GPIO12 e 13 hanno il pull-down).
   Puoi già usare il pulsante: tieni premuto il **GIALLO 2 secondi** → il Raspberry si riavvia.
   (Oppure: `sudo reboot`.)
2. Dopo il riavvio rientra con `ssh` e guarda i messaggi del servizio:

   ```bash
   journalctl -u pulsanti-volumio -b
   ```

   Devono esserci `Avvio pulsanti_volumio...`, `GPIO aperti su ...` e `Pulsante ... pronto.`
   Per seguirli in diretta: `journalctl -u pulsanti-volumio -f` (esci con Ctrl+C).
3. Prova lo spegnimento: tieni premuto il **ROSSO 2 secondi**.

> **Dopo lo spegnimento** aspetta che il **LED verde** del Raspberry smetta di lampeggiare,
> poi togli corrente dall'**interruttore dietro**.
> Il Raspberry si riaccende **solo togliendo e ridando corrente** (il pulsante rosso non lo riaccende).

---

## 7. Dopo un aggiornamento di Volumio

Un aggiornamento può cancellare i file aggiunti al sistema. Controlla:

```bash
systemctl status pulsanti-volumio
grep gpio=12 /boot/userconfig.txt
```

Se il servizio non c'è più (`could not be found`) o manca la riga:

```bash
cd /home/volumio/pulsanti
sudo bash installa.sh
```

Se anche la cartella `/home/volumio/pulsanti` è sparita, ripeti prima il punto 3 (copia con `scp`).
Poi riavvia una volta.

---

## 8. Rimuovere tutto

```bash
cd /home/volumio/pulsanti
sudo bash installa.sh --rimuovi
```

Toglie il servizio, il programma da `/usr/local/bin/` e da `/boot/userconfig.txt` solo la riga
`gpio=12,13=ip,pu` (prima fa la copia di sicurezza). Poi riavvia.

---

## Se qualcosa non va

| Messaggio | Cosa fare |
|---|---|
| `occupati da un altro programma (EBUSY)` | il servizio è già attivo (`sudo systemctl stop pulsanti-volumio`) oppure GPIO12/13 sono assegnati nel plugin GPIO Buttons: toglili dal plugin |
| `permesso negato` | lancia con `sudo` |
| `chip GPIO 'pinctrl-bcm...' non trovato` | il kernel non offre `/dev/gpiochip*` per il chip del Pi: annota il messaggio completo |
| `il kernel deve essere 5.10 o successivo` | Volumio troppo vecchio: aggiornare Volumio |
| `ERRORE: il comando ... non è riuscito` | lo spegnimento non è partito; il servizio resta in ascolto e si può ripremere |

Con un errore il servizio esce e systemd lo rilancia ogni 5 secondi.
