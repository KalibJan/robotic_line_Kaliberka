class Logger:
    """Log simulace - vypisuje zprávy na obrazovku a umí je uložit do souboru."""

    def __init__(self, vypisovat=True):
        self.zaznamy = []           # všechny zapsané řádky
        self.vypisovat = vypisovat  # False = nevypisovat na obrazovku (hodí se v testech)

    def zapis(self, text):
        # vypíše řádek na obrazovku a zároveň si ho zapamatuje
        if self.vypisovat:
            print(text)
        self.zaznamy.append(text)

    def uloz(self, nazev_souboru):
        # uloží všechny řádky do textového souboru
        # "w" = zápis (přepíše starý soubor), utf-8 kvůli české diakritice
        with open(nazev_souboru, "w", encoding="utf-8") as soubor:
            soubor.write("\n".join(self.zaznamy))   # spojí řádky, každý na nový řádek