# Tehnici de programare

Popa Marius, grupa SI261

## Unde găsești fiecare lucrare

| Lucrare | Cod și date | Raport |
| --- | --- | --- |
| Laboratorul 1 · Funcții, metode și importuri web | [Arhiva cu exerciții](web_lab_Popa_Marius.zip) | [Raport Word](LabPython_PopaMarius_.docx) |
| Laboratorul 2 · Pwn College | Exercițiile sunt prezentate în raport | [Raport Word](L2_PopaMarius.docx) |
| Laboratorul 4 · Codédex și LearnPython | Exercițiile sunt prezentate în raport | [Raport Word](L4_PopaMarius.docx) |
| Laboratorul 6 · Forensics și steganografie | [Arhiva laboratorului](lab6.7z) | [Raport Markdown](raport.md) |
| Laboratorul 8 · GitHub pas cu pas | [Laboratorul_8](Laboratorul_8/) | |
| Laboratorul 9 · Colecții | [arsenal/privesc](arsenal/privesc/) | [Raport JSON](arsenal/privesc/enum.json) |
| Laboratorul 10 · Funcții și excepții | [arsenal/aparare](arsenal/aparare/) | |
| Laboratorul 11 · Obiecte și clase | [arsenal/windows](arsenal/windows/) | [Raport PDF](Lab11_PopaMarius.pdf) |
| Laboratorul 13 · with și pytest | [arsenal/forensics](arsenal/forensics/) și [reparare](reparare/) | [Raport PDF](Lab13_PopaMarius.pdf) |
| Exercițiul Trusa HTTP | [Popa_Marius](Popa_Marius/) | |
| Examen · Atestarea 1 | [Examen/1](Examen/1/) | |

Numărul laboratorului 1 este cel de pe coperta raportului web. Pentru laboratoarele 3, 5, 7 și 12 nu am identificat fișiere marcate cu aceste numere.

## Ce face fiecare fișier

### Laboratorul 1 · Exerciții web

- [LabPython_PopaMarius_.docx](LabPython_PopaMarius_.docx) prezintă exercițiile de importuri, cereri HTTP, funcții și module.
- [web_lab_Popa_Marius.zip](web_lab_Popa_Marius.zip) conține scripturile `part1_imports.py`, `part2_methods.py`, `part3_functions.py` și `part4_modules.py`, câte unul pentru fiecare parte. `webtools.py` adună funcțiile, iar `main.py` le apelează. `headers.json` păstrează anteturile, iar `report.csv` și `report.json` conțin rezultatele.

### Laboratoarele 2 și 4

- [L2_PopaMarius.docx](L2_PopaMarius.docx) documentează exercițiile din Pwn College.
- [L4_PopaMarius.docx](L4_PopaMarius.docx) documentează exercițiile din Codédex și LearnPython.

### Laboratorul 6 · Forensics și steganografie

- [lab6.7z](lab6.7z) conține `decode.py` pentru decodarea mesajelor, `fisa.json` cu rezultatul decodării și `test_decode.py` pentru verificare. `forensics.py` analizează fișierele și imaginea, `gasit.zip` este arhiva extrasă, iar `stego.png` este imaginea cu mesajul ascuns. În arhivă se mai găsesc probele și raportul Word.
- [raport.md](raport.md) descrie mesajele recuperate, coordonatele din metadate și conținutul arhivei ascunse.

### Laboratorul 8 · GitHub pas cu pas

- [exercitiu-git/README.md](Laboratorul_8/exercitiu-git/README.md) este fișierul folosit pentru prima actualizare din exercițiu.
- [exercitiu-git/salut.py](Laboratorul_8/exercitiu-git/salut.py) afișează mesajul de salut.
- [exercitiu-git/.gitignore](Laboratorul_8/exercitiu-git/.gitignore) exclude mediul virtual și memoria cache Python.
- [exercitiu-2/README.md](Laboratorul_8/exercitiu-2/README.md) este fișierul de pornire al celui de-al doilea exercițiu Git.

### Laboratorul 9 · Colecții

- [enum.py](arsenal/privesc/enum.py) citește capturile SUID, sudo și cron și grupează constatările.
- [enum.json](arsenal/privesc/enum.json) conține raportul generat.
- [diferenta.py](arsenal/privesc/diferenta.py) găsește căile SUID apărute față de lista de referință.
- [test_diferenta.py](arsenal/privesc/test_diferenta.py) verifică diferența dintre mulțimi și citirea capturii de referință.
- [suid.txt](arsenal/privesc/start/suid.txt) conține căile SUID din captură, iar [baza_suid.txt](arsenal/privesc/start/baza_suid.txt) este lista de referință.
- [sudo.txt](arsenal/privesc/start/sudo.txt) conține regulile sudo, iar [crontab.txt](arsenal/privesc/start/crontab.txt) conține sarcinile programate.

### Laboratorul 10 · Funcții și excepții

- [parse_auth.py](arsenal/aparare/parse_auth.py) citește jurnalul și numără autentificările eșuate pe adresă IP.
- [detector.py](arsenal/aparare/detector.py) aplică un prag și afișează rezultatul în terminal sau JSON.
- [test_detector.py](arsenal/aparare/test_detector.py) verifică numărarea și validarea pragului.
- [auth.log](arsenal/aparare/start/auth.log) este jurnalul de probă.

### Laboratorul 11 · Obiecte și clase

- [inventar.py](arsenal/windows/inventar.py) definește clasele Proces, Eveniment și Inventar și afișează alarmele.
- [test_inventar.py](arsenal/windows/test_inventar.py) verifică egalitatea obiectelor și detectarea unui proces suspect.
- [procese.json](arsenal/windows/start/procese.json) conține lista de procese, iar [evenimente.json](arsenal/windows/start/evenimente.json) conține jurnalul Windows.
- [Lab11_PopaMarius.pdf](Lab11_PopaMarius.pdf) explică rezultatele și include ieșirile din terminal.

### Laboratorul 13 · with și pytest

- [arsenal/forensics/amprente.py](arsenal/forensics/amprente.py) identifică tipul fișierului și calculează amprenta SHA-256.
- [arsenal/forensics/test_amprente.py](arsenal/forensics/test_amprente.py) verifică tipurile, amprenta imaginii și scanarea folderului.
- [reparare/amprente.py](reparare/amprente.py) este versiunea corectată a uneltei de la lucrarea B.
- [reparare/test_amprente.py](reparare/test_amprente.py) conține testele originale folosite pentru verificarea reparațiilor.
- În [probe pentru lucrarea A](arsenal/forensics/probe/) și [probe pentru lucrarea B](reparare/probe/), `arhiva.zip`, `imagine.png` și `raport.pdf` verifică recunoașterea formatelor, iar `note.txt` verifică rezultatul pentru un format fără semnătură cunoscută.
- [Lab13_PopaMarius.pdf](Lab13_PopaMarius.pdf) arată ieșirea scanării și testele rulate după fiecare corecție.

### Exercițiul Trusa HTTP

- [httptools.py](Popa_Marius/httptools.py) conține funcțiile pentru cereri, anteturi, răspunsuri și sesiuni HTTP.
- [main.py](Popa_Marius/main.py) rulează trusa și afișează rezultatele.
- [requirements.txt](Popa_Marius/requirements.txt) declară biblioteca `requests`.

### Examen și fișiere tehnice

- [Examen/1/checker.py](Examen/1/checker.py) conține funcțiile pentru exercițiile de verificare HTTP.
- [Examen/1/main.py](Examen/1/main.py) rulează exemplele pentru atestare.
- `__init__.py` marchează pachetele Python. `.gitignore` exclude fișierele generate de Python și pytest, iar `.gitkeep` a fost folosit pentru a păstra folderul examenului când era gol.
