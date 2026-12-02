# Prva prezentacija: Bloom filter (do 5 minuta)

## 1. Problem i motivacija (oko 45 sekundi)

Puna tema projekta je „Heširanje podataka promjenljive dužine. Blumov filter.” Danas predstavljamo osnovni filter, a na sljedećoj vježbi detaljnije ćemo objasniti kako heširamo ulaze različitih dužina i zašto je to potrebno filteru.

Zamislimo bazu s velikim brojem identifikatora. Često želimo znati postoji li neki identifikator prije nego što obavimo skuplju pretragu. Tačna struktura mora čuvati vrijednosti, što može zahtijevati više memorije. Bloom filter daje kompaktnu prethodnu provjeru uz prihvatanje mogućih lažno pozitivnih odgovora. Ušteda memorije ili vremena u konkretnom sistemu tek će se izmjeriti.

## 2. Kako radi (oko 1 minute)

Počinjemo s m bitova postavljenih na nulu. Za svaki dodani element izračunamo k pozicija i postavimo pripadajuće bitove na 1. Za provjeru izračunamo iste pozicije: ako je makar jedan bit 0, element sigurno nije dodan; ako su svi 1, element možda postoji jer su bitove mogli postaviti drugi elementi.

## 3. Demonstracija (oko 1,5 minuta)

Pokrenuti `python demo.py`. Pokazati parametre m=16 i k=3, pozicije svakog dodanog voća i promjenu bitova. Kod provjere objasniti oba moguća odgovora. `voce-10` nije dodano, ali filter kaže „možda postoji”: to je lažno pozitivan rezultat zbog preklapanja bitova. Pravi odgovor znamo samo zato što u demonstraciji imamo listu ubačenih vrijednosti.

## 4. Šta smo uradili i šta slijedi (oko 1 minute)

Urađena je struktura sa stvarno upakovanim bitovima, determinističkim SHA-256 pozicijama, dodavanjem i provjerom te osnovnim testovima. Slijede detaljnije objašnjenje heširanja ulaza različitih dužina, izbor parametara, counting Bloom filter, mjerenje lažno pozitivnih rezultata, grafici, poređenje s tačnim skupom i izvještaj. Početni izvori su originalni Bloomov rad i pregled Brodera i Mitzenmachera, navedeni u planu.

## 5. Moguća pitanja (oko 45 sekundi)

- **Zašto nema lažno negativnih?** Dodavanje postavlja sve provjeravane bitove i nijedna operacija ih ne briše; isti tekst daje iste pozicije. To važi uz ispravnu implementaciju i nepromijenjene parametre.
- **Kako nastaje lažno pozitivan odgovor?** Svi bitovi neubačenog elementa već su postavljeni dodavanjem drugih elemenata.
- **Zašto ne brišemo element?** Brisanje zajedničkog bita moglo bi proizvesti lažno negativan odgovor za drugi element.
- **Čemu različiti indeksi kod SHA-256?** Indeks zajedno s tekstom daje deterministički različite ulaze za izračun pozicija; pozicije se ipak mogu poklopiti.
- **Može li se iz filtera vratiti sadržaj?** Ne: bitovi ne čuvaju same vrijednosti.

Oba člana tima trebaju pokrenuti primjer i razumjeti kod i objašnjenje prije prezentacije.
