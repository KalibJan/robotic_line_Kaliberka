class Part:
    """Jedny dveře auta, které putují po lince."""

    def __init__(self, cislo, druh):
        self.cislo = cislo        # pořadové číslo dveří (1, 2, 3, ...)
        self.druh = druh          # "přední" nebo "zadní"
        self.stav = "surový"      # na začátku jsou všechny dveře surové

    def __str__(self):
       # aby se v logu vypsalo "dveře č. 3 (přední)"
        return f"dveře č. {self.cislo} ({self.druh})"