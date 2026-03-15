<h1>Client CoAP</h1>

<h3>:information_source: Scurtă descriere a protocolului CoAP:</h3>

> [!NOTE]
> Constrained Application Protocol (CoAP) este un protocol de comunicație conceput special pentru dispozitivele și rețelele cu resurse limitate.
> <br>Aceste dispozitive pot avea microcontrolere cu putere de procesare redusă, memorie limitată și conectivitate prin rețele instabile sau cu lățime de bandă mică.<br><br>

Printre principalele caracteristici ale CoAP se numără:
- Suport pentru multicast, util în rețelele de senzori.
- Compatibilitate ușoară cu HTTP, permițând integrarea cu aplicațiile Web existente.
- Securitate prin utilizarea DTLS (Datagram Transport Layer Security).

> [!NOTE]
> CoAP este dezvoltat de IETF (Internet Engineering Task Force) și este definit în standardul RFC 7252. Protocolul oferă un model de comunicare cerere/răspuns asemănător cu HTTP, dar este mult mai eficient și adaptat mediilor constrânse.

CoAP funcționează, de obicei, peste UDP (User Datagram Protocol), ceea ce îi oferă latență scăzută și o amprentă de rețea minimă, fiind ideal pentru aplicații M2M (machine-to-machine) precum:
- automatizarea clădirilor
- managementul energiei
- controlul iluminatului
- monitorizarea mediului și a sănătății.

<h3>:flags: Tipuri de mesaje in CoAP:</h3>

> [!NOTE]
> Protocolul CoAP (Constrained Application Protocol) definește patru tipuri principale de mesaje, fiecare având un rol specific în comunicarea dintre dispozitivele IoT. 
> <br>Aceste mesaje sunt transmise peste UDP, un protocol simplu și eficient, dar nesigur, motiv pentru care CoAP implementează propriul mecanism de confirmare și retransmisie.

1. Confirmable (CON) – Mesaj confirmabil:
   - Este cel mai important tip de mesaj, folosit atunci când este necesară confirmarea livrării.
   - După trimiterea unui mesaj CON, receptorul trebuie să răspundă cu un Acknowledgement (ACK).
   - Dacă expeditorul nu primește ACK într-un anumit interval de timp, acesta retransmite mesajul.
   - Asigură o comunicare fiabilă peste UDP.

2. Non-confirmable (NON) – Mesaj neconfirmabil:
   - Se utilizează atunci când nu este nevoie de confirmarea livrării.
   - Nu necesită răspuns ACK, reducând traficul și consumul de energie.
   - Este ideal pentru date frecvente sau tolerante la pierdere, cum ar fi citiri periodice de la senzori.

3. Acknowledgment (ACK) – Mesaj de confirmare:
   - Este răspunsul la un mesaj Confirmable (CON).
   - Poate fi gol (doar confirmarea primirii) sau poate conține și răspunsul la cerere (de exemplu, conținutul resursei cerute).

4. Reset (RST) – Mesaj de resetare:
   - Este trimis atunci când un nod primește un mesaj pe care nu îl recunoaște sau nu îl poate procesa.
   - Indică faptul că receptorul nu are contextul necesar pentru acel mesaj (de exemplu, ID de mesaj necunoscut).
   - Servește la menținerea consistenței între noduri.
  
<h3>:rotating_light: Formatul mesajului care trebuie transmis si reguli de comunicatie:</h3>

> [!NOTE]
> Mesajul protocolului CoAP este format în modul următor:

<img width="1089" height="389" alt="image" src="https://github.com/user-attachments/assets/f9da675f-0c4c-423e-b463-599a97d12ab4" /><br><br>

1. Version (Ver):
   - Număr întreg fără semn pe 2 biți.
   - Indică versiunea protocolului CoAP.
> [!IMPORTANT]
> Implementările care respectă această specificație <b>TREBUIE</b> să seteze acest câmp la valoarea 1 (01 în binar).

2. Type (T):
   - Număr întreg fără semn pe 2 biți.
   - Indică tipul mesajului, care poate fi:
       - Confirmable (0)
       - Non-confirmable (1)
       - Acknowledgment (2)
       - Reset (3)
    
3. Token Length (TKL):
   - Număr întreg fără semn pe 4 biți.
   - Indică lungimea câmpului <b>Token</b> (de lungime variabilă), exprimată în octeți (între 0 și 8).
> [!WARNING]
> Valorile 9–15 sunt rezervate, <b>NU TREBUIE</b> să fie utilizate la trimitere și <b>TREBUIE</b> să fie tratate ca eroare de format al mesajului dacă sunt întâlnite.

4. Code:
   - Număr întreg fără semn pe 8 biți, împărțit în două părți:
       - un subcâmp de 3 biți pentru <b>clasă</b> (cei mai semnificativi biți)
       - un subcâmp de 5 biți pentru <b>detaliu</b> (cei mai puțin semnificativi biți)
   - Codul este documentat în formatul <b>"c.dd"</b>
   - Clasa poate indica:
       - 0 – o cerere (request)
       - 2 – un răspuns de succes (success response)
       - 4 – un răspuns de tip eroare de la client (client error response)
       - 5 – un răspuns de tip eroare de la server (server error response)

> [!IMPORTANT]
> Toate celelalte valori ale clasei sunt rezervate. <b>TREBUIE</b> să fie tratate ca o eroare de format al mesajului.

> [!TIP]
> Ca excepție specială, codul 0.00 indică un mesaj gol (Empty message).

Coduri aferente implementării protocolului CoAP:
  - Pentru cereri:
    <table>
      <tr>
        <th>Code</th>
        <th>Method</th>
      </tr>
      <tr>
        <td>0.01</td>
        <td>GET</td>
      </tr>
      <tr>
        <td>0.02</td>
        <td>POST</td>
      </tr>
      <tr>
        <td>0.03</td>
        <td>PUT</td>
      </tr>
      <tr>
        <td>0.04</td>
        <td>DELETE</td>
      </tr>
      <tr>
        <td>0.05</td>
        <td>MOVE</td>
      </tr>
      <tr>
        <td>0.06</td>
        <td>UPLOAD</td>
      </tr>
    </table>
> [!TIP]
> <b>MOVE</b> este un nouă metoda de cerere. Are ca rol mutarea unei resurse dintr-o locatie in alta.
> <br>Are urmatoarea structura serializată a payload-ului: {“source”: “/cale/veche”, “destination”: “/cale/noua”}
  - Pentru răspunsuri de succes:
    <table>
      <tr>
        <th>Code</th>
        <th>Method</th>
      </tr>
      <tr>
        <td>2.01</td>
        <td>CREATED</td>
      </tr>
      <tr>
        <td>2.02</td>
        <td>DELETED</td>
      </tr>
      <tr>
        <td>2.03</td>
        <td>VALID</td>
      </tr>
      <tr>
        <td>2.04</td>
        <td>CHANGED</td>
      </tr>
      <tr>
        <td>2.05</td>
        <td>CONTENT</td>
      </tr>
    </table>

- Pentru erori de la client:
      <table>
      <tr>
        <th>Code</th>
        <th>Method</th>
      </tr>
      <tr>
        <td>4.00</td>
        <td>BAD REQUEST</td>
      </tr>
      <tr>
        <td>4.01</td>
        <td>UNAUTHORIZED</td>
      </tr>
      <tr>
        <td>4.02</td>
        <td>BAD OPTION</td>
      </tr>
      <tr>
        <td>4.03</td>
        <td>FORBIDDEN</td>
      </tr>
      <tr>
        <td>4.04</td>
        <td>NOT FOUND</td>
      </tr>
      <tr>
        <td>4.05</td>
        <td>METHOD NOT ALLOWED</td>
      </tr>
      <tr>
        <td>4.06</td>
        <td>NOT ACCEPTABLE</td>
      </tr>
      <tr>
        <td>4.12</td>
        <td>PRECONDITION FAILED</td>
      </tr>
      <tr>
        <td>4.13</td>
        <td>REQUEST ENTITY TOO LARGE</td>
      </tr>
      <tr>
        <td>4.15</td>
        <td>UNSUPPORTED CONTENT FORMAT</td>
      </tr>
    </table>

- Pentru o eroare de la server:
      <table>
      <tr>
        <th>Code</th>
        <th>Method</th>
      </tr>
      <tr>
        <td>5.00</td>
        <td>INTERVAL SERVER ERROR</td>
      </tr>
      <tr>
        <td>5.01</td>
        <td>NOT IMPLEMENTED</td>
      </tr>
      <tr>
        <td>5.02</td>
        <td>BAD GETAWAY</td>
      </tr>
      <tr>
        <td>5.03</td>
        <td>SERVICE UNAVAILABLE</td>
      </tr>
      <tr>
        <td>5.04</td>
        <td>GETAWAY TIMEOUT</td>
      </tr>
      <tr>
        <td>5.05</td>
        <td>PROXYING NOT SUPPORTED</td>
      </tr>
    </table>

5. Message ID:
    - Număr întreg fără semn pe 16 biți
    - Utilizat pentru detectarea mesajelor duplicate.    
6. Token:
    - Lungimea este între 0 și 8 octeți.
    - Acesta este folosit pentru a corela cererile cu răspunsurile, asemănător cu un identificator unic al tranzacției.
> [!TIP]
> Lungimea este indicată de câmpul <b>TKL</b> din header.


7. Options:
    - Lungime variabilă (poate lipsi sau conține mai multe opțiuni).
    - Structura unei opțiuni:
        - Option Delta: indică diferența dintre codul numeric al acestei opțiuni și al celei precedente (pentru compresie).
        - Option Length: lungimea valorii opțiunii în octeți.
        - Option Value: conținutul efectiv al opțiunii.
> [!NOTE]
> Scopul acestui câmp este de a transporta metadate suplimentare despre cerere sau răspuns, cum ar fi URI-ul, tipul conținutului, etag-uri etc.

8. Payload:
    - Conține datele transmise.
> [!IMPORTANT]
> Acesta este precedat de un <b>Payload Marker</b> care are valoarea <b>0xFF</b>, ce are ca scop delimitarea campului Options de cel de Payload.


<h3>📦 Metoda de împachetare și despachetare    a datelor:</h3>

<h4>4.1 Împachetarea datelor: </h4>
Pentru a putea fi trimise și procesate, datele trebuie împachetate, despachetate și încapsulate conform unor parametri bine definiți între client și server. Astfel, serializarea pachetului se face manual, urmărind formatul CoAP. Construirea header-ului constă în operații pe biți pentru a așeza în mod corect câmpurile Version, Type, TKL, urmând ca biții corespunzători câmpurilor Code, Message ID și Token să fie concatenați la final.

> [!NOTE]
> Pe lângă cele 4 coduri de metode predefinite, se va aloca codul 0.05 noii metode MOVE. Se utlizează această abordare pentru ca operația să fie una atomică, evitând riscul apariției unei erori în care fișierul se șterge, iar apoi operația de adăugare în directorul nou eșuează.

Pentru a construi câmpul Options se utilizează algoritmul standardizat CoAP- se sortează crescător lista de opțiuni dintre cele relevante pentru operația curentă, se iterează prin listă și se calculează diferența (delta) dintre opțiunea actuală și cea precedentă și se codifică. În ultimul pas se adaugă Payload Marker-ul 0xFF, urmat de datele încapsulate.

| Opțiune | Număr CoAP | Tip | Explicație | 
| --- | --- | --- | --- |
| Uri-Path | 11 | Critical | Reprezintă calea resursei, necesară pentru ca serverul să știe ce fișier sau director dorește clientul să acceseze, creeze sau să șteargă. |
| Content-Format | 12 | Elective | Reprezintă formatul datelor (Payload). Clientul o folosește pentru a informa serverul cum să interpreteze octeții din Payload. Utilă în comenzile POST- pentru încărcare și MOVE- specificare sursă și destinație. |
| Accept | 17 | Elective | Reprezintă formatul așteptat ca și răspuns. Clientul o folosește pentru a specifica formatul dorit al datelor pe care le primește înapoi, după GET, forțând serverul să trimită lista de fișiere în acel format. |
| Block2 | 23 | Elective | Reprezintă markerul pentru specificarea unui transfer pe blocuri la descărcare. Se utilizează pentru fișiere mari. Clientul trimite GET cu Block2 pentru a cere primul bloc, iar apoi continuă să ceară blocurile următoare. |
| Block1 | 27 | Elective | Reprezintă markerul pentru specificarea unui transfer pe blocuri la încărcare. Clientul fragmentează fișierul local și trimite fiecare bloc, incluzând opțiunea Block1. Se specifică serverului numărul blocului curent și indică dacă mai urmează blocuri de trimis. |
| Size1 | 60 | Elective | Reprezintă dimensiunea payload-ului la trimitere. Se poate folosi în combinație cu Block1, pentru a anunța serverul de la început care este dimensiunea totală a fișierului care urmează să fie transferat. Acest lucru permite serverului să verifice din timp spațiul disponibil. |
| Size2 | 28 | Elective | Reprezintă dimensiunea payload-ului la descărcare. Serverul o include în răspunsul la GET pentru a anunța clientul cât de mari sunt datele. Clientul poate folosi această informație pentru a iniția transferul Block2. |

<h4>4.2 Despachetarea datelor:</h4>
Se parcurge procesul invers împachetării datelor- se extrag câmpurile Version, Type, TKL, Code și Message ID din primii 4 octeți. Se citește un număr de octeți egal cu TKL pentru a obține Token-ul. Se parcurg toți octeții până la Payload Marker și se calculează numărul fiecărei opțiuni, adunându-se valoarea delta la numărul opțiunii precedente. Payload-ul reprezintă partea care a rămas după marker-ul 0xFF, date care au un format propriu.


<h3>📋 Payload:</h3>
Fiecare mesaj CoAP trimis între client și server are următorul format fix de două câmpuri: 

```
path|content;
```

- path- calea completă către resursă
- content- (opțional) conținutul fișierului sau al folderului

> [!IMPORTANT]
> Câmpurile sunt separate de caracterul ```|```.
Pentru operația MOVE se folosește un nou delimitator în câmpul path (```~```) pentru a separa calea veche de cea nouă. 
Fiecare mesaj se termină cu marker-ul de final ```;```.



* Comanda GET:
  
&nbsp;&nbsp;&nbsp;&nbsp; ` [header]path_to_file|content; ` 

&nbsp;&nbsp;--> în cazul unui GET pe folder, câmpul `content` din răspuns va conține toate numele fișierelor conținute de folder, semnalate prin markerele de început și sfârșit <>
  
* Comanda CREATE:
  
 &nbsp;&nbsp;&nbsp;&nbsp; ` [header]path_nou|; `

&nbsp;&nbsp;--> câmpul ```content``` lipsește deoarece câmpul ```path_nou``` conține toate datele legate de destinație

* Comanda UPLOAD:
  
 &nbsp;&nbsp;&nbsp;&nbsp; ` [header]path_nou|content; `
 
 &nbsp;&nbsp;--> câmpul ```path_nou``` este de forma ```path_parinte/nume_fisier```

 * Comanda DOWNLOAD:

&nbsp;&nbsp;&nbsp;&nbsp; ` [header]path_to_file|; `

&nbsp;&nbsp;--> câmpul ```content``` lipsește

* Comanda DELETE:
  
&nbsp;&nbsp;&nbsp;&nbsp; ` [header]path_to_file|; `

&nbsp;&nbsp;--> câmpul ```content``` lipsește

&nbsp;&nbsp;--> câmpul ```file_type``` a fost eliminat deoarece nu se mai fac diferențe între fișiere și foldere la trimiterea comenzii

* Comanda MOVE:

&nbsp;&nbsp;&nbsp;&nbsp; ` [header]path_compus|; `

&nbsp;&nbsp;--> câmpul ```path_compus``` este compus din ```path_sursa~path_destinație```

&nbsp;&nbsp;--> câmpul ```content``` lipsește


> [!NOTE]
> Toate răspunsurile vor fi de forma: ` [header]path_to_file|content; `
> Câmpurile ```file_type``` si ```action``` au fost scoase din payload pentru eliminarea redundanței. 

Pentru **DOWNLOAD**, câmpul `content` poate fi gol în cerere, dar obligatoriu completat în răspuns cu datele fișierului.

Pentru confirmarea sau negarea stării unei acțiuni se vor folosi codurile de răspuns din Header amintite anterior.


<h3>:hammer: Structura aplicației:</h3>
Aplicația este gândită modular, pentru a fi ușor de testat și extins pe viitor. Astfel, logica de protocol este separată de client și de GUI.

```text
root/
|
|--> client/
|    |-- main_client.py        
|    |-- gui_client.py         
|    |-- coap_client.py        
|
|--> general/
|    |-- coap_protocol.py      
|    |-- coap_codes.py
|    |-- packet_generator.py
|    |-- thread_generator.py
|    |-- token_generator.py       
|    |-- token_list.py       
```

Descrierea fiecărui fișier:
* **client/main_client.py:** Punctul de start al aplicației, inițializarea tuturor componentelor.
* **client/gui_client.py:** Interfața grafică a aplicației; apelează funcția `general_request` din coap_client.py pentru a trimite cereri către server.
* **client/coap_client.py:** Definește funcțiile pentru trimiterea cererilor CoAP; creează socket-ul UDP, formează pachetul întreg, trimite cererea la server, așteaptă răspunsul și mai apoi îl prelucrează.
* **general/coap_protocol.py:** Definește structura unui pachet CoAP; conține implementarea funcțiilor de împachetare și despachetare a datelor.
* **general/coap_codes.py:** Definește toate codurile generale și necesare- tipuri de mesaje, coduri de metode și de răspuns.
* **general/thread_generator.py:** Genereaza si porneste thread-urile responsabile de trimiterea, primirea de mesaje si actualizarea interfetei
* **general/token_generator.py:** Genereaza un token de lungime data pentru fiecare pachet CoAP
* **general/packet_generator.py:** Genereaza un packet specific pentru fiecare actiune pe care o indeplineste clientul: GET, DELETE, MOVE, etc:
* **general/token_list.py:** Contine o lista responsabila de verificarea primirii raspunsurilor pachetelor trimise de client ce sunt de tip CON.



<h3>:loudspeaker: Modul de comunicare client - server și invers:</h3>
Prin interfața grafică clientul trimite cereri către server, iar acesta ascultă constant pe acel port, procesează pachetul primit și răspunde înapoi cu mesaje corespunzătoare în funcție de cererea inițiată.<br><br>
În continuare este prezentată diagrama de secvență pentru o operație de DOWNLOAD asupra unui fișier:
<img width="7765" height="4945" alt="diagrama_secventa" src="https://github.com/user-attachments/assets/e227c8dd-4ad4-491f-8ba2-f85f45764c22" />


&nbsp; :arrow_right: Client -> Server:

Utilizatorul are posibilitatea de a alege din interața grafică unul dintre cele două moduri de transmisie a pachetelor- Non Confirmabile (NON) și Confirmable (CON). În funcție de alegerea făcută, fluxul este următorul: 

<p align="center">
  <img width="334" height="536" alt="diagrama_client_server" src="https://github.com/user-attachments/assets/b9a4eb91-4366-45f0-b9fb-574786a2855f" />
</p>


&nbsp; :arrow_left: Server -> Client:

Serverul ascultă pe portul UDP stabilit, primește cererea clientului și o decodifică. În funcție de metoda selectată, se află în unul dintre cele două cazuri:

- Clientul face o cerere de tip GET (afișarea conținutului unui folder/ fișier), DELETE (ștergere): Deoarece aceste cereri sunt rapide, serverul va răspunde imediat cu pachetul care reprezintă și Acknowledge-ul și răspunsul. Clientul nu trimite nimic înapoi.
- Clientul face o cerere de tip POST (salvarea unui fișier), MOVE (mutarea unui fișier într-un folder indicat): În cazul în care serverul nu poate răspunde imediat la o operație costisitoare, va trimite inițial doar un ACK pentru a confirma primirea cererii. Odată prelucrată, se va trimite răspunsul propriu-zis. Clientul trebuie să trimită în acest caz un mesaj de ACK înapoi serverului.

<h3>➿ Diagrama de stări:</h3>
<img width="2232" height="1518" alt="diagrama_stari" src="https://github.com/user-attachments/assets/10e6af8f-6ca0-4d0d-a3e8-ffecbff0a5b4" />


<h3>💻 Interfața cu utilizatorul:</h3>

<table>
  <tr>
    <td align="center">
      <p>Pagina Home demo</p>
      <img src="https://github.com/user-attachments/assets/4cf64278-0553-4679-881d-6298d15841d6" alt="homepage" width="1100" />
    </td>
    <td align="center">
      <p>Pagina Home actuală</p>
      <img width="1100" height="1018" alt="interfata_actuala" src="https://github.com/user-attachments/assets/0559638c-a9a1-49e3-9302-a60369efe011" />
    </td>
  </tr>
</table>

 
<h3>📖 Bibliografie:</h3>
1. RFC7252: The Constrained Application Protocol (CoAP): https://www.rfc-editor.org/rfc/pdfrfc/rfc7252.txt.pdf

2. CustomTkinter Documentation: https://customtkinter.tomschimansky.com/documentation/

