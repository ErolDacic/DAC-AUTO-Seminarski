# DAC AUTO – Sistem za upravljanje prodajom vozila

## Opis projekta

DAC AUTO predstavlja web aplikaciju razvijenu u Python programskom jeziku korišćenjem Streamlit framework-a. Aplikacija je namijenjena vođenju kompletne evidencije polovnih vozila u auto-placu, uključujući upravljanje vozilima, dodatnim troškovima, prodajama i finansijskim rezultatima.

Sistem omogućava jednostavno i centralizovano upravljanje svim podacima kroz moderan korisnički interfejs, uz trajno čuvanje podataka u SQLite bazi.

---

# Cilj projekta

Glavni cilj projekta je razvoj funkcionalnog informacionog sistema koji omogućava:

- evidenciju vozila;
- pregled i pretragu vozila;
- izmjenu i brisanje podataka;
- evidenciju dodatnih troškova;
- upravljanje prodajama;
- automatski obračun finansijskih pokazatelja;
- grafički prikaz statistike;
- izvoz podataka u CSV format.

---

# Glavne funkcionalnosti

## Upravljanje vozilima

- Dodavanje novih vozila
- Pregled svih vozila
- Pretraga vozila
- Filtriranje po različitim kriterijumima
- Izmjena podataka
- Brisanje vozila

---

## Upravljanje troškovima

Za svako vozilo moguće je evidentirati:

- servis
- registraciju
- transport
- rezervne djelove
- pripremu vozila
- ostale troškove

Svi troškovi automatski ulaze u obračun ulaganja.

---

## Upravljanje prodajom

Aplikacija omogućava:

- evidentiranje prodaje;
- automatsku promjenu statusa vozila;
- pregled svih prodaja;
- poništavanje prodaje;
- vraćanje vozila na stanje.

---

## Finansijski izvještaji

Sistem automatski prikazuje:

- broj vozila na stanju;
- ukupnu nabavnu vrijednost;
- dodatne troškove;
- ukupno ulaganje;
- ukupnu prodajnu vrijednost;
- očekivanu zaradu;
- finansijske pokazatelje.

---

## Izvoz podataka

Omogućen je izvoz podataka u CSV format radi arhiviranja ili dalje analize.

---

# Korišćene tehnologije

- Python
- Streamlit
- SQLite
- Pandas
- Matplotlib
- Pytest
- HTML
- CSS

---

# Struktura projekta

```text
DAC_AUTO_SEMINARSKI
│
├── app.py
├── config.py
├── database.py
├── ui.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── pages/
│
├── tests/
│
├── assets/
│
├── data/
│
└── .streamlit/
```

# Arhitektura sistema

```text
Korisnik
      │
      ▼
Streamlit korisnički interfejs
      │
      ▼
Poslovna logika aplikacije
      │
      ▼
database.py
      │
      ▼
SQLite baza podataka
```

---

# Instalacija projekta

## 1. Kloniranje projekta

```bash
git clone LINK_GITHUB_REPOZITORIJUMA
```

Otvoriti direktorijum projekta:

```bash
cd DAC_AUTO_SEMINARSKI
```

---

## 2. Kreiranje virtuelnog okruženja

Windows:

```bash
python -m venv .venv
```

Aktivacija:

```bash
.venv\Scripts\activate
```

---

## 3. Instalacija biblioteka

```bash
pip install -r requirements.txt
```

---

# Pokretanje aplikacije

```bash
streamlit run app.py
```

Nakon pokretanja aplikacija će biti dostupna na:

```text
http://localhost:8501
```

---

# Baza podataka

Aplikacija koristi SQLite bazu podataka.

Podaci se trajno čuvaju i ostaju dostupni nakon ponovnog pokretanja aplikacije.

Baza sadrži tabele za:

- vozila;
- dodatne troškove;
- prodaje.

---

# Testiranje

Projekat koristi Pytest za testiranje osnovnih funkcionalnosti baze podataka.

Pokretanje testova:

```bash
pytest
```

---

# Namjena sistema

Sistem je namijenjen:

- auto-placevima;
- prodavcima polovnih vozila;
- vlasnicima auto-kuća;
- zaposlenima koji vode evidenciju o vozilima i prodaji.

---

# Buduća unapređenja

Moguća unapređenja sistema:

- prijava korisnika;
- različite korisničke uloge;
- cloud baza podataka;
- PDF izvještaji;
- unos fotografija vozila;
- evidencija kupaca;
- rezervacije vozila;
- online verzija aplikacije;
- mobilna aplikacija.

---

# Autor

**Erol Dacić**

Seminarski rad iz predmeta **Programiranje i algoritmi**.

Univerzitet Donja Gorica (UDG)