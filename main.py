"""Simulace robotické linky na výrobu dveří automobilu."""

from logger import Logger
from part import Part
from production_line import ProductionLine
from robots import Assembler, Inspector, Painter, Welder

# NASTAVENÍ SIMULACE
POCET_PREDNICH = 5        # kolik předních dveří se vyrobí
POCET_ZADNICH = 5         # kolik zadních dveří se vyrobí
DT = 1                    # délka jednoho časového kroku

SVAR_PREDNI = 3           # časy cyklů robotů (v časových krocích)
SVAR_ZADNI = 2
CAS_LAKOVANI = 2
CAS_MONTAZE = 2
CAS_KONTROLY = 1

PORUCHA_SVARECE = 0.05    # pravděpodobnost poruchy v jednom kroku (0.05 = 5 %)
PORUCHA_LAKOVNY = 0.03
PORUCHA_MONTERA = 0.04
PORUCHA_KONTROLY = 0.01
DOBA_OPRAVY = 3           # jak dlouho trvá oprava po poruše

ZMETKOVITOST = 0.10       # 10 % dveří kontrola vyřadí jako zmetek
SOUBOR_LOGU = "log.txt"   # kam se uloží log


def main():
    logger = Logger()

    # roboti v pořadí, jak stojí na lince
    roboti = [
        Welder(SVAR_PREDNI, SVAR_ZADNI, PORUCHA_SVARECE, DOBA_OPRAVY),
        Painter(CAS_LAKOVANI, PORUCHA_LAKOVNY, DOBA_OPRAVY),
        Assembler(CAS_MONTAZE, PORUCHA_MONTERA, DOBA_OPRAVY),
        Inspector(CAS_KONTROLY, ZMETKOVITOST, PORUCHA_KONTROLY, DOBA_OPRAVY),
    ]

    # vytvoření dveří: nejdřív přední, pak zadní (čísla 1, 2, 3, ...)
    dily = []
    for i in range(POCET_PREDNICH):
        dily.append(Part(i + 1, "přední"))
    for i in range(POCET_ZADNICH):
        dily.append(Part(POCET_PREDNICH + i + 1, "zadní"))

    # sestavení linky a spuštění simulace
    linka = ProductionLine(roboti, dily, logger)
    linka.spust(DT)

    # statistiky se vypíšou a zapíšou i do logu
    logger.zapis("")
    for radek in linka.statistiky():
        logger.zapis(radek)

    logger.uloz(SOUBOR_LOGU)
    print(f"\nLog byl uložen do souboru {SOUBOR_LOGU}")


# spustí se jen při přímém spuštění souboru (ne při importu, např. v testech)
if __name__ == "__main__":
    main()