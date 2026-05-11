# Laboratorijska Avtomatizacija: QuantStudio 5 Data Integrator

## Opis rešitve
Sistem za avtomatsko zajemanje podatkov iz qPCR naprave QuantStudio 5. Program spremlja izvozno mapo, validira vhodne podatke (CSV), dodaja časovne žige v zahtevanem formatu `[hhmmssddmmllll]` in shranjuje rezultate v SQL bazo.

## Ključne funkcionalnosti
- **Avtomatizacija:** Uporaba `watchdog` za zaznavanje datotek v realnem času.
- **Validacija:** Preverjanje formatov, praznih podatkov in pretvorba decimalnih ločil.
- **Robustnost:** Idempotenca (preprečevanje podvajanja) in beleženje napak v `logs` tabelo.
- **Arhitektura:** SQLAlchemy ORM za lažjo zamenjavo baze (npr. prehod iz SQLite na PostgreSQL).

## Navodila za zagon
1. Namestite Python 3.12+.
2. Ustvarite virtualno okolje: `python -m venv venv`.
3. Aktivirajte okolje: `.\venv\Scripts\activate`.
4. Namestite knjižnice: `pip install sqlalchemy watchdog pandas`.
5. Inicializirajte bazo: `python database.py`.
6. Zaženite glavni program: `python main.py`.

## Tehnologije
- **Jezik:** Python
- **Baza:** SQLite (preko SQLAlchemy)
- **Obdelava podatkov:** Pandas