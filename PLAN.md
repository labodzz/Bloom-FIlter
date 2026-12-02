# Plan projekta: Heširanje podataka promjenljive dužine i Bloom filter

## Cilj i primjer primjene

Povezati heširanje tekstualnih podataka promjenljive dužine s Bloom filterom i ispitati može li filter smanjiti broj nepotrebnih provjera u većem skupu podataka. Primjer: prije pretrage baze identifikatora provjeriti filter. Ako kaže „sigurno nije prisutan”, pretraga baze se preskače; ako kaže „možda prisutan”, potvrđuje se u stvarnom skupu. Filter uvodi lažno pozitivne odgovore, pa nije zamjena za tačnu bazu.

## Četiri segmenta / prezentacije

| Termin | Segment i ono što treba pokazati |
|---|---|
| 2.12. — laboratorijska 3 | **1. Bloom filter:** problem, ideja, bitovi, osnovna uloga heširanja i demonstracija dodavanja, provjere i lažno pozitivnog rezultata. Najaviti da će naredna prezentacija detaljnije obraditi heširanje podataka promjenljive dužine. Ovaj segment je implementiran. |
| 16.12. — laboratorijska 4 | **2. Heširanje promjenljive dužine:** tekst različitih dužina, UTF-8, SHA-256, sažetak fiksne dužine, računanje pozicija i kolizije; povezati dodavanje i provjeru u filteru s istim izračunima. Pripremiti demonstraciju, prve rezultate i radnu verziju izvještaja s literaturom, teorijom i metodologijom. Ako bude vremena, pokazati početnu counting verziju. |
| 30.12. — laboratorijska 5 | **3. Napredna verzija i rezultati:** implementirati i prikazati counting Bloom filter s kontrolisanim brisanjem; dovršiti testove i rezultate te uporediti obični i counting Bloom filter i tačnu strukturu, uz jasno razdvojenu memoriju i vrijeme. Dovršiti izvještaj od 10–20 stranica i finalnu prezentaciju. Ovo je termin finalnih prezentacija prema uputama. |
| 6.1. — laboratorijska 6 | **4. Finalna prezentacija i diskusija:** predstaviti cjelokupan rad, rezultate i ograničenja; prisustvovati prezentacijama drugih i učestvovati u diskusiji. Pripremiti se i za predstavljanje na 30.12. ako je tim tada raspoređen. |

Na 30.12. je i tutorijal; termin grupe 1 se naknadno dogovara. Potvrditi s asistentom da su četiri planirana izlaganja moguća i koji je tačno termin finalne prezentacije: raspored navodi finalne prezentacije na obje posljednje vježbe, ali ne garantuje pojedinačnu prezentaciju tima na oba termina. Predaja PDF-a na Zamger najkasnije prema zvaničnom roku; obezbijediti traženi template jer u dostavljenom tekstu URL nije naveden.

## Kako su dijelovi teme povezani

Bloom filter treba za svaki element odrediti više pozicija u bitnom nizu. U ovoj implementaciji tekst promjenljive dužine pretvara se u UTF-8 bajtove; SHA-256 računa sažetak fiksne dužine za tekst kojem je dodan indeks, a ostatak pri dijeljenju s m daje poziciju. Isti tekst i parametri daju iste pozicije pri dodavanju i provjeri; različiti elementi ili indeksi mogu dati istu poziciju. Filter koristi heširanje, ali nije svako heširanje Bloom filter.

Za drugu prezentaciju pripremiti jasnu demonstraciju kratkih, dugih i Unicode ulaza, prikaz broja UTF-8 bajtova, dužine sažetka i pozicija. Moguće je ispitati raspodjelu dobivenih pozicija kao dopunski eksperiment, ali ona nije posebna stavka teme. Heširanje kao dio zadatka treba objasniti i u izvještaju, ne samo spomenuti u kontekstu filtera.

## Napredna verzija: counting Bloom filter

Umjesto pojedinačnih bitova čuvaju se brojači. Dodavanje povećava brojače na izračunatim pozicijama, a brisanje ih smanjuje; provjera traži da su svi odgovarajući brojači veći od nule. Time se omogućava brisanje uz dodatnu potrošnju memorije. Filter sam ne može pouzdano potvrditi članstvo: brisati se smije samo za element za koji vanjski tačan izvor potvrđuje da je stvarno dodan i nije već obrisan. U implementaciji treba obraditi ponovljene pozicije i spriječiti prelijevanje brojača, jer u suprotnom može doći do lažno negativnih odgovora.

Demonstracija treba pokazati dodavanje, provjeru i sigurno brisanje uz očuvanje drugih elemenata. Eksperiment će uporediti stopu lažno pozitivnih odgovora, memoriju i vrijeme operacija s običnim filterom i tačnim Python skupom. Parametri i opterećenje moraju biti jasno navedeni; rezultati će se izmjeriti, ne unaprijed pretpostaviti.

## Plan mjerenja

- Napraviti deterministički generisane jedinstvene identifikatore i odvojene skupove ubačenih i neubačenih elemenata; navesti veličinu i način generisanja.
- Mjeriti lažno pozitivne odgovore kao broj neubačenih koji su prošli filter podijeljen s ukupnim brojem provjerenih neubačenih. Provjeriti da ubačeni nemaju lažno negativnih odgovora.
- Uporediti empirijsku stopu s teorijskom aproksimacijom `(1 - exp(-k*n/m))**k`, uz više vrijednosti m, k i n; prikazati grafikone i navesti ograničenja aproksimacije.
- Uporediti vrijeme i memoriju s Python `set`-om uz pošten opis šta je mjereno: bitni niz filtera nije ukupna memorija Python objekta, a set pohranjuje stvarne vrijednosti. Vrijeme mjeriti ponovljeno i navesti okruženje.

## Izvještaj i odgovornosti

Izvještaj treba sadržavati pregled naučne literature i citate, teoriju, pseudokod, javni repozitorij i alate, opis podataka, rezultate i vizualizacije, zaključak, moguća proširenja i reference. Navedite tačno koji AI model je korišten i za šta, prema stvarnoj upotrebi; oba člana trebaju razumjeti sve dijelove. Podijelite rad u paru, ali zajedno provjerite kod, izvore i rezultate.

## Početni naučni izvori

1. B. H. Bloom, “Space/Time Trade-offs in Hash Coding with Allowable Errors,” *Communications of the ACM*, 13(7), 422–426, 1970. https://doi.org/10.1145/362686.362692 — izvorni rad o kompromisu prostora, vremena i dozvoljenih grešaka.
2. A. Broder i M. Mitzenmacher, “Network Applications of Bloom Filters: A Survey,” *Internet Mathematics*, 1(4), 485–509, 2004. https://doi.org/10.1080/15427951.2004.10129096 — pregled teorije i mrežnih primjena; [dostupni tekst](https://www.eecs.harvard.edu/~michaelm/postscripts/im2005b.pdf).

Ovo je početak pregleda, ne gotov pregled literature; dodatne izvore treba pročitati, provjeriti i citirati u izvještaju.
