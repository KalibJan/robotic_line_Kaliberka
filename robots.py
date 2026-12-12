import random                          # náhodná čísla kvůli poruchám
from abc import ABC, abstractmethod    # pro abstraktní třídu


class Robot(ABC):
    """Společný předpis pro všechny roboty na lince (abstraktní třída)."""

    def __init__(self, nazev, vstupni_stav, cas_cyklu, porucha, doba_opravy):
        # parametry robota
        self.nazev = nazev
        self.vstupni_stav = vstupni_stav  # robot bere jen dveře v tomto stavu
        self.cas_cyklu = cas_cyklu        # jak dlouho trvá zpracování jedněch dveří
        self.porucha = porucha            # pravděpodobnost poruchy v jednom kroku (0 až 1)
        self.doba_opravy = doba_opravy

        # výchozí stav
        self.stav = "čeká"                # "čeká", "pracuje" nebo "porucha"
        self.fronta = []                  # dveře, které na robota čekají
        self.hotove = []                  # dokončené dveře, čekají na předání dál
        self.prostoje = 0                 # čas, kdy robot nepracoval

        # vnitřní údaje, mění je jen robot sám (zapouzdření)
        self._aktualni_dil = None         # dveře, na kterých právě pracuje
        self._zbyva_prace = 0
        self._zbyva_opravy = 0

    def prijmi(self, dil):
        # dveře ve špatném stavu robot odmítne
        if dil.stav != self.vstupni_stav:
            return False
        self.fronta.append(dil)           # přidá dveře na konec fronty
        return True

    def cas_prace(self, dil):
        # svářeč tuto metodu přepíše (přední dveře svařuje déle)
        return self.cas_cyklu

    @abstractmethod
    def process(self, dil):
        """Zpracuje dveře – každý robot jinak."""

    def tick(self, dt):
        """Jeden časový krok robota. Vrací seznam zpráv pro log."""
        zpravy = []

        # porucha -> robot se jen opravuje
        if self.stav == "porucha":
            self.prostoje += dt
            self._zbyva_opravy -= dt
            if self._zbyva_opravy <= 0:   # oprava hotová, pokračuje v práci
                self.stav = "pracuje"
                zpravy.append(f"{self.nazev}: opraven, pokračuje v práci")
            return zpravy

        # robot čeká -> vezme si další dveře z fronty, pokud nějaké jsou
        if self.stav == "čeká":
            if not self.fronta:           # fronta je prázdná -> prostoj
                self.prostoje += dt
                return zpravy
            self._aktualni_dil = self.fronta.pop(0)   # vezme první dveře z fronty
            self._zbyva_prace = self.cas_prace(self._aktualni_dil)
            self.stav = "pracuje"
            zpravy.append(f"{self.nazev}: začal pracovat na {self._aktualni_dil}")

        # robot pracuje -> s malou pravděpodobností se porouchá
        if random.random() < self.porucha:  # náhodné číslo 0 až 1
            self.stav = "porucha"
            self._zbyva_opravy = self.doba_opravy
            zpravy.append(f"{self.nazev}: PORUCHA (oprava potrvá {self.doba_opravy})")
            return zpravy

        # jinak se práce posune o jeden krok
        self._zbyva_prace -= dt
        if self._zbyva_prace <= 0:        # práce hotová
            dil = self._aktualni_dil
            self.process(dil)             # zpracuje dveře (každý robot jinak)
            self.hotove.append(dil)       # linka je pak předá dalšímu robotovi
            zpravy.append(f"{self.nazev}: dokončil {dil} -> {dil.stav}")
            self._aktualni_dil = None
            self.stav = "čeká"

        return zpravy

class Welder(Robot):
    """Svářeč - svaří plechy dveří."""

    def __init__(self, cas_predni, cas_zadni, porucha, doba_opravy):
        # super() zavolá konstruktor třídy Robot; svářeč bere jen surové dveře
        super().__init__("Svářeč", "surový", cas_predni, porucha, doba_opravy)
        self.cas_predni = cas_predni
        self.cas_zadni = cas_zadni

    def cas_prace(self, dil):
        # přepisuje metodu z Robota: přední dveře jsou větší -> svařují se déle
        if dil.druh == "přední":
            return self.cas_predni
        return self.cas_zadni

    def process(self, dil):
        dil.stav = "svařený"


class Painter(Robot):
    """Lakovna - nalakuje svařené dveře."""

    def __init__(self, cas_cyklu, porucha, doba_opravy):
        super().__init__("Lakovna", "svařený", cas_cyklu, porucha, doba_opravy)

    def process(self, dil):
        dil.stav = "nalakovaný"


class Assembler(Robot):
    """Montér - namontuje panty a zámek."""

    def __init__(self, cas_cyklu, porucha, doba_opravy):
        super().__init__("Montér", "nalakovaný", cas_cyklu, porucha, doba_opravy)

    def process(self, dil):
        dil.stav = "smontovaný"


class Inspector(Robot):
    """Kontrola - dveře pustí jako hotové, nebo vyřadí jako zmetek."""

    def __init__(self, cas_cyklu, zmetkovitost, porucha, doba_opravy):
        super().__init__("Kontrola", "smontovaný", cas_cyklu, porucha, doba_opravy)
        self.zmetkovitost = zmetkovitost  # pravděpodobnost zmetku (0 až 1), 0.10 = 10 %

    def process(self, dil):
        # náhodně rozhodne, jestli jsou dveře zmetek
        if random.random() < self.zmetkovitost:
            dil.stav = "zmetek"
        else:
            dil.stav = "hotový"
    