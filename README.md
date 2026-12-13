# Simulace robotické linky na výrobu dveří automobilu

Semestrální práce z předmětu Objektově orientované programování (ČVUT FS).

Program simuluje výrobní linku, na které čtyři roboti postupně zpracovávají dveře automobilu: **svařování → lakování → montáž → kontrola kvality**. Simulace běží v diskrétních časových krocích. Roboti mají omezený čas cyklu, vlastní frontu dveří, mohou se porouchat a kontrola část dveří vyřadí jako zmetek. Výstupem je log událostí a statistiky výkonu linky.

## Struktura projektu

| Soubor | Obsah |
|---|---|
| `main.py` | nastavení simulace a její spuštění |
| `part.py` | třída `Part` – jedny dveře (číslo, druh, stav) |
| `robots.py` | abstraktní třída `Robot` a roboti `Welder`, `Painter`, `Assembler`, `Inspector` |
| `production_line.py` | třída `ProductionLine` – řídí linku a předává dveře mezi roboty |
| `logger.py` | třída `Logger` – výpis logu na obrazovku a do souboru |
| `test_line.py` | základní testy |

## Popis simulace

**Dveře** jsou dvou druhů – přední a zadní. Během výroby se mění jejich stav:

```
surový → svařený → nalakovaný → smontovaný → hotový / zmetek
```

**Roboti** (v pořadí na lince):

| Robot | Činnost | Přijímá dveře | Čas cyklu |
|---|---|---|---|
| `Welder` | svaří plechy dveří | surové | 3 kroky (přední), 2 kroky (zadní) |
| `Painter` | nalakuje dveře | svařené | 2 kroky |
| `Assembler` | namontuje panty a zámek | nalakované | 2 kroky |
| `Inspector` | zkontroluje kvalitu, cca 10 % vyřadí | smontované | 1 krok |

- Každý robot má vlastní frontu a je vždy ve stavu **čeká**, **pracuje** nebo **porucha**.
- Robot přijme jen dveře ve stavu, který je pro něj určený, jiné odmítne.
- Při práci se robot může s malou pravděpodobností porouchat, po opravě pokračuje v práci.
- Simulace skončí, když jsou všechny dveře hotové nebo vyřazené.

## Použité principy OOP

- **Abstrakce** – abstraktní třída `Robot` s metodami `process(part)` a `tick(dt)`.
- **Dědičnost** – `Welder`, `Painter`, `Assembler` a `Inspector` dědí z `Robot`.
- **Polymorfismus** – každý robot má vlastní `process()`, `Welder` navíc přepisuje `cas_prace()`.
- **Kompozice** – `ProductionLine` obsahuje roboty, dveře a logger a řídí jejich spolupráci.
- **Zapouzdření** – každý objekt si spravuje svůj vnitřní stav sám.

## Instalace

Potřeba je jen **Python 3**, žádné další knihovny se neinstalují.

```
git clone https://github.com/KalibJan/robotic_line_Kaliberka.git
cd robotic_line_Kaliberka
```

## Spuštění

```
py main.py
```

(na Linuxu / macOS `python3 main.py`)

Program vypíše log událostí a na konci statistiky. Log se zároveň uloží do souboru `log.txt`.

Ukázka výstupu:

```
[čas   1] Svářeč: začal pracovat na dveře č. 1 (přední)
[čas   3] Svářeč: dokončil dveře č. 1 (přední) -> svařený
[čas  20] Svářeč: PORUCHA (oprava potrvá 3)
...
===== STATISTIKY LINKY =====
Celková doba výroby: 31
Hotové dveře: 9
Zmetky: 1
Úspěšnost kontroly: 90.0 %
Prostoje robotů:
  Svářeč: 6
  Lakovna: 10
  Montér: 11
  Kontrola: 21
```

Poruchy a zmetky jsou náhodné, proto se výsledky při každém spuštění liší.

## Nastavení

Všechny parametry (počet dveří, časy cyklů, pravděpodobnosti poruch, doba opravy, zmetkovitost) jsou na začátku souboru `main.py`.

## Testy

```
py -m unittest -v
```