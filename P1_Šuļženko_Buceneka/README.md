# P1 · Gatavošanas taimeri

Programmā varat izveidot gatavošanas soļus un katram iestatīt taimeri. Kad viens taimeris sasniedz nulli, automātiski sākas nākamais nepabeigtais solis sarakstā. Varat apturēt atpakaļskaitīšanu, pievienot laiku un atkārtot saglabātas komandas. Soļi un makro glabājas līdz programmas aizvēršanai.

## Kā palaist programmu

1. Ar labo peles pogu noklikšķiniet uz ZIP faila un izvēlieties **Extract All**.
2. Atveriet VS Code, izvēlieties **File -> Open Folder** un atveriet izpakoto mapi. Tajā jābūt `main.py`, `komandas.py` un `README.md`.
3. Izvēlieties **Terminal -> New Terminal** un ievadet `py main.py`.

Nepieciešams Python 3.11 vai jaunāks ar Tkinter. Ja komanda `py` nav pieejama, izmēģiniet `python main.py` vai `python3 main.py`. Debian un Ubuntu vidē Tkinter ir pieejams pakotnē `python3-tk`.

## Komandas

Ievadiet vienu komandu laukā **Teksta komanda**. Nospiediet **Izpildīt** vai **Enter**.

- `pievienot Vārīt pastu: 8 min` - pievieno soli ar jaunu numuru un astoņu minūšu taimeri. Aiz nosaukuma liciet kolu. Ilgumam izmantojiet veselu skaitli no 1 līdz 999999 un vienību `sek`, `min` vai `st`.
- `saraksts` - parāda soļus tabulā.
- `dzest 2` vai `dzēst 2` - dzēš soli ar numuru 2. Soļa numuru skatiet kolonnā **Nr.**

Ja komanda ir kļūdaina, programma parāda, kas jāizlabo. Saraksts paliek tāds pats.

## Pogas

- **Izpildīt** - izpilda teksta laukā ierakstīto komandu.
- **Atsaukt** - atceļ pēdējo pievienošanu vai dzēšanu. Varat spiest vairākas reizes. Dzēstais solis atgriežas ar savu numuru un sākotnējā vietā.
- **Sākt / turpināt** - palaiž izvēlēto taimeri vai turpina to pēc pauzes. Ja neesat izvēlējies soli, sākas pirmais nepabeigtais solis.
- **Pauze** - aptur izvēlētā aktīvā taimera atpakaļskaitīšanu un saglabā atlikušo laiku.
- **Atiestatīt** - aptur izvēlēto taimeri un atjauno tā sākotnējo ilgumu.
- **Pievienot laiku** - izvēlies nepabeigtu soli, ieraksti, cik minūtes pievienot, un nospied pogu vai **Enter**. Sākumā laukā ir `2`.

Kolonnā **Ilgums** redzams sākumā norādītais laiks. Kolonnā **Atlicis** redzams, cik laika vēl palicis. Kad taimeris sasniedz `00:00`, pie soļa parādās **Pabeigts**.

## Kā lietot makro

Makro saglabā pievienošanas un dzēšanas komandas, lai tās varētu atkārtot ar vienu pogu.

1. Nospiediet **Sākt ierakstu**.
2. Izpildiet vismaz divas pievienošanas vai dzēšanas komandas. Piemēram, ievadiet `pievienot Ūdens: 3 sek` un `pievienot Pasta: 5 sek`.
3. Nospiediet **Beigt ierakstu**, lai saglabātu makro.
4. Nospiediet **Palaist makro**. Šajā piemērā programma pievienos divus soļus ar jauniem numuriem. Lai palaistu taimerus, nospiediet **Sākt / turpināt**.

Jauns ieraksts aizstāj iepriekšējo makro. Ierakstīšanas laikā pogas **Atsaukt** un **Palaist makro** ir pelēkas. Ja makro kādu komandu nevar izpildīt, tas tajā vietā apstājas. Iepriekš izpildītās izmaiņas varat atsaukt pa vienai.

## Kā darbojas kods

- `main.py` izveido logu un pogas, parāda paziņojumus un atjauno taimeru tabulu.
- `komandas.py` pārbauda ievadi un pārvalda soļus, taimerus, darbību vēsturi un makro.

No komandas `pievienot Vārīt pastu: 8 min` programma izveido triādi `("PIEVIENOT", "Vārīt pastu", 480)`. Tās trīs lauki ir operators, soļa nosaukums un ilgums sekundēs. Funkcija `izpildit` izpilda gan no teksta komandām izveidotās triādes, gan makro saglabātās triādes.

## Pārbaužu rezultāti

1. Pievienojot soli, tabulā parādījās tā numurs un dati.
2. Komanda `saraksts` parādīja esošos soļus. Tukšam sarakstam parādījās paziņojums.
3. Dzēšot esošu soli, tas pazuda no saraksta.
4. Nezināma komanda vai trūkstoši dati parādīja kļūdu. Saraksts nemainījās.
5. Mēģinot dzēst neesošu soli, parādījās kļūda. Saraksts nemainījās.
6. Trīs atsaukšanas atjaunoja sākotnējo sarakstu ar tiem pašiem numuriem.
7. Divas makro palaišanas katra pievienoja divus soļus ar jauniem numuriem. Katru varēja atsaukt atsevišķi.
8. Makro apstājās pie kļūdas. Iepriekš izpildīto izmaiņu varēja atsaukt.

Pārbaudīti arī secīgu taimeru palaišana, pauze, turpināšana, atiestatīšana un minūšu pievienošanna. Nederīga minūšu vērtība parādīja kļūdu.

## Izmantotie materiāli un rīki

Izmantoti P1 tehniskā uzdevuma piemēri un 7.–9. lekcijas materiāli par komandu analīzi, triādēm, atsaukšanu un makro. Pirmkoda, README un pārbaužu sagatavošanā izmantots OpenAI Codex.

[Projekta repozitorijs](https://github.com/KarolinaBuceneka/adaptive-search)
