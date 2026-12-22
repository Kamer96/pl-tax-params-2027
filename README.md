# pl-tax-params-2027

Otwarty, weryfikowany zbior oficjalnych parametrow podatkowych, skladek ZUS (JDG), limitow firmowych oraz terminow ustawowych w Polsce na rok **2027** (JSON, CSV, ICS + lekkie helpery TypeScript/Python, licencja MIT / CC-BY-4.0).

Live mirror (CORS `Access-Control-Allow-Origin: *`, gotowe pod Google Sheets i aplikacje webowe):
- Dokumentacja i podglad: https://dataradar24.com/dane/
- Interaktywny kalkulator UoP / B2B / JDG 2027: https://dataradar24.com/kalkulator/
- Kalendarz dni wolnych i terminow 2027: https://dataradar24.com/kalendarz-2027/

## Co zawiera pakiet (`schemaVersion: pl-2027.1`)

- `data/parametry-pl-2027.json` - kompletny zestaw wskaźnikow 2027 z sumą kontrolną SHA-256 i podstawami prawnymi (`Dz.U. 2026 poz. 1213`, `Dz.U. 2026 poz. 26`, `M.P. poz. 1163`, `Tabela 191/A/NBP/2026`).
- `data/stawki-nbp-zus-2027.csv` - płaska tabela CSV gotowa do bezposredniego importu w Arkuszach Google i Excelu.
- `data/terminy-jdg-2027.ics` - 17 zweryfikowanych terminow JDG/ZUS/PIT na 2027 rok z przesunieciami weekendowymi (m.in. **1 lutego 2027** Maly ZUS Plus, **22 lutego 2027** zmiana formy opodatkowania CEIDG, **30 kwietnia 2027** PIT za 2026 oraz wszystkie 12 terminow ZUS).
- `src/ksefTransfer.ts` - walidator identyfikatora KSeF oraz generator tytulu przelewu B2B / MPP od 1 stycznia 2027 r. (zero zaleznosci).
- `python/pl_tax_2027.py` - prosty modul Pythona do przeliczania wariantow Skala vs Liniowy vs Ryczalt na bazie `parametry-pl-2027.json`.

## Szybkie uzycie

### 1. Google Sheets (`=IMPORTDATA`)

Wklej do komorki `A1` w Arkuszach Google:

```excel
=IMPORTDATA("https://dataradar24.com/dane/stawki-nbp-zus-2027.csv")
```

### 2. Kalendarz Google / Apple / Outlook (`.ics`)

Pobierz bezposrednio:
`https://dataradar24.com/dane/terminy-jdg-2027.ics` (lub lokalny plik `data/terminy-jdg-2027.ics`) i zaimportuj do kalendarza firmowego.

### 3. Najwazniejsze zweryfikowane kwoty na 2027 rok

| Parametr 2027 | Wartosc | Podstawa |
| :--- | ---: | :--- |
| Placa minimalna brutto (etat) | 4 950,00 zl | Dz.U. 2026 poz. 1213 |
| Minimalna stawka godzinowa brutto | 32,30 zl/h | Dz.U. 2026 poz. 1213 |
| Duzy ZUS JDG z chorobowym (bez zdr.) | 2 052,15 zl/mc | podstawa 6 019,80 zl (60% z 10 033 zl) |
| Duzy ZUS JDG bez chorobowego (bez zdr.) | 1 904,66 zl/mc | zus.pl |
| Preferencyjny ZUS z chorobowym | 469,85 zl/mc | podstawa 1 485,00 zl (30% placy min.) |
| Minimalna skladka zdrowotna (od lutego 2027) | 445,50 zl/mc | 9% z 100% placy min. (styczen: 432,54 zl) |
| Limit odliczenia zdrowotnej (liniowy 19%) | 15 100,00 zl/rok | Monitor Polski poz. 1163 |
| Limit dzialalnosci nierejestrowanej | 11 137,50 zl/kw. | 225% placy minimalnej |
| Maly podatnik i limit ryczaltu (2 mln EUR) | 8 754 000 zl | Tabela NBP 191/A/NBP/2026 (4,3770 zl) |
| Termin Maly ZUS Plus 2027 | 2027-02-01 | przesuniety z niedzieli 31.01.2027 |
| Termin zmiany formy opodatkowania JDG | 2027-02-22 | przesuniety z soboty 20.02.2027 |

### 4. Walidacja ID KSeF i tytul przelewu B2B (`src/ksefTransfer.ts`)

```ts
import { validateKsefNumber, buildB2bTransferTitle } from './src/ksefTransfer';

const ksefId = '5261040828-20270105-A1B2C3-D4E5F6-1A';
console.log(validateKsefNumber(ksefId)); // true
console.log(buildB2bTransferTitle({ ksefId, vatPln: 230.00, buyerNip: '5261040828', splitPayment: true }));
```

### 5. Test Pythona

```bash
python python/pl_tax_2027.py
```

## Zrodla pierwotne i zastrzezenie

Dane pochodza wylacznie z oficjalnych publikacji ISAP/Dziennik Ustaw, Ministerstwa Finansow (`podatki.gov.pl`), ZUS (`zus.pl`), NBP (`nbp.pl`) oraz `biznes.gov.pl`. Repozytorium ma charakter informacyjno-programistyczny i nie stanowi indywidualnej porady podatkowej.

Szczegolowe omowienia i kalkulatory przegladarkowe:
- https://dataradar24.com/artykuly/zmiany-od-1-stycznia-2027-polska-podatki-zus-ksef-placa-minimalna/
- https://dataradar24.com/artykuly/skladki-zus-2027-jdg-duzy-zus-preferencyjny-maly-zus-plus-zdrowotna/
- https://dataradar24.com/artykuly/zmiana-formy-opodatkowania-jdg-2027-termin-22-lutego-skala-liniowy-ryczalt/
- https://dataradar24.com/artykuly/l4-praca-w-drugim-miejscu-2027-nowe-zasady-zwolnien-lekarskich-zus/
