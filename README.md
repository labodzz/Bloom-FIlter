# Bloom filter — grupni projekt

Projekt istražuje kako Bloom filter može smanjiti broj nepotrebnih pretraga u većem skupu podataka. Prvi segment sadrži osnovnu implementaciju i mali demonstracijski primjer; mjerenja, vizualizacije i izvještaj slijede u narednim segmentima.

## Pokretanje

Potreban je Python 3.9 ili noviji; koriste se samo standardne biblioteke. U terminalu u ovom direktoriju:

```bash
python demo.py
python -m unittest discover -s tests -v
```

Na nekim Windows instalacijama umjesto `python` treba koristiti `py`.

## Sadržaj

- `bloom_filter.py` — osnovna struktura, dodavanje i provjera članstva.
- `demo.py` — ispis pozicija i bitova za mali primjer.
- `tests/` — provjera osnovnih svojstava.
- `PLAN.md` — četiri segmenta i obaveze po terminima.
- `PREZENTACIJA_1.md` — priprema petominutne prezentacije.

Filter pohranjuje bitove u `bytearray`, a za svaku poziciju koristi SHA-256 s različitim indeksom. Odgovor „možda postoji” nije dokaz članstva: potrebno je provjeriti stvarni skup. Obični Bloom filter ne podržava sigurno pojedinačno brisanje jer elementi mogu dijeliti bitove. Broj bitova i hash funkcija zasad se zadaju ručno; izbor optimalnih parametara i eksperimentalna analiza planirani su kasnije.

## Eksperiment s UCI SMS skupom

Pokretanje: `python experiment_sms.py`. Skripta čita `data/sms_spam_collection.zip`, provjerava njegov SHA-256 i zapisuje `results/sms_results.json`. Skup podataka: Almeida i Hidalgo, SMS Spam Collection (2011), UCI, https://doi.org/10.24432/C5CC84, licenca CC BY 4.0. Original: https://archive.ics.uci.edu/dataset/228/sms+spam+collection.

Eksperiment provjerava tačno podudaranje kompletnog teksta poruke, a ne prepoznavanje spama. Nakon uklanjanja duplikata teksta i miješanja uz seed 42, 70% jedinstvenih poruka dodaje se u filter, a preostalih 30% koristi kao negativni upiti. Parametri 4, 8 i 12 bitova po ubačenom elementu koriste k = round((m/n) ln 2). Niz je upakovan u bajtove, a navedena dužina niza u rezultatima ne uključuje ukupnu memoriju Python objekata. Broj lažno pozitivnih dijeli se s brojem negativnih upita. Radi se o jednoj podjeli podataka; mjerenje vremena, analiza varijabilnosti i counting filter su budući rad.

Za laboratorijsku 4 potrebna je radna verzija izvještaja. Poveznica u zadatom PDF-u vodi na ACM small standard predložak: https://www.overleaf.com/latex/templates/association-for-computing-machinery-acm-small-standard-format-template/sksvmbxyfhnw.
