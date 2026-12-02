# Projekt: Heširanje podataka promjenljive dužine i Bloom filter

## Cilj i dogovor

Grupni studentski projekt treba predstaviti najmanje četiri puta. Puna tema je „Heširanje podataka promjenljive dužine. Blumov filter.” Prvi segment je osnovni Bloom filter s demonstracijom. Drugi segment posebno objašnjava heširanje tekstova različitih dužina i kako filter koristi hash vrijednosti; tada treba pripremiti i radnu verziju izvještaja. Counting Bloom filter s kontrolisanim brisanjem planiran je najkasnije za treći segment; uporediti obje verzije i Python set mjerenjem memorije, vremena i lažno pozitivnih rezultata. Nemoj predstavljati planirane funkcionalnosti i rezultate kao gotove.

Raspored, obaveze po terminima, plan eksperimenta i izvori su u PLAN.md. Prezentacije su kratke (do 5 minuta), a oba člana trebaju razumjeti kod i rezultate. Do 16.12. pripremiti i radnu verziju izvještaja. Finalne prezentacije su 30.12. i 6.1.; s asistentom potvrditi tačan termin tima i mogućnost četiri izlaganja. Izvještaj treba imati 10–20 stranica, koristiti traženi template i navesti stvarno korištene AI modele i svrhe.

## Tehničke napomene

Python 3.9+, standardna biblioteka; pokretanje `python demo.py`, testiranje `python -m unittest discover -s tests -v`. Obični filter koristi upakovane bitove i determinističke SHA-256 pozicije. Counting filter tek treba izraditi: obraditi ponovljene pozicije, izbjeći prelijevanje brojača i dopustiti brisanje samo kad je članstvo potvrđeno vanjskim tačnim izvorom. Ne izmišljati podatke, rezultate ili izvore.
