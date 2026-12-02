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
