class ProductionLine:
    """Výrobní linka - obsahuje roboty a dveře a řídí, jak dveře putují mezi roboty."""

    def __init__(self, roboti, dily, logger):
        self.roboti = roboti      # seznam robotů v pořadí, jak stojí na lince
        self.dily = dily          # všechny dveře, které se mají vyrobit
        self.logger = logger      # kam se zapisují zprávy
        self.cas = 0              # aktuální čas simulace
        self.vystup = []          # dveře, které prošly celou linkou (hotové i zmetky)

        # na začátku jdou všechny dveře do fronty prvního robota
        for dil in dily:
            self._predej(dil, 0)

    def _predej(self, dil, index_robota):
        # předá dveře robotovi s daným pořadím (0 = první robot)
        robot = self.roboti[index_robota]
        if not robot.prijmi(dil):         # robot dveře odmítl -> zapíše se do logu
            self._zapis(f"{robot.nazev}: ODMÍTNUL {dil} (stav '{dil.stav}')")

    def _zapis(self, text):
        # zapíše zprávu do logu i s aktuálním časem, např. "[čas   5] ..."
        self.logger.zapis(f"[čas {self.cas:3}] {text}")

    def krok(self, dt):
        """Jeden časový krok celé linky."""
        self.cas += dt

        # 1) každý robot udělá svůj krok, jeho zprávy jdou do logu
        for robot in self.roboti:
            for zprava in robot.tick(dt):
                self._zapis(zprava)

        # 2) dokončené dveře jdou k dalšímu robotovi, od posledního na výstup
        for index, robot in enumerate(self.roboti):   # enumerate dá pořadí i robota
            while robot.hotove:                       # dokud má robot hotové dveře
                dil = robot.hotove.pop(0)
                if index + 1 < len(self.roboti):      # existuje další robot?
                    self._predej(dil, index + 1)
                else:
                    self.vystup.append(dil)           # poslední robot -> konec linky

    def je_hotovo(self):
        # všechny dveře prošly celou linkou?
        return len(self.vystup) == len(self.dily)

    def spust(self, dt=1, max_cas=10000):
        """Spouští kroky, dokud nejsou všechny dveře hotové (max_cas je pojistka)."""
        self._zapis("Simulace spuštěna")
        while not self.je_hotovo() and self.cas < max_cas:
            self.krok(dt)
        self._zapis("Simulace skončila")

    def statistiky(self):
        """Vrátí statistiky linky jako seznam řádků textu."""
        # spočítá hotové dveře a zmetky
        hotove = 0
        zmetky = 0
        for dil in self.vystup:
            if dil.stav == "hotový":
                hotove += 1
            else:
                zmetky += 1

        # úspěšnost kontroly v procentech (pozor na dělení nulou)
        if hotove + zmetky > 0:
            uspesnost = hotove / (hotove + zmetky) * 100
        else:
            uspesnost = 0

        radky = [
            "===== STATISTIKY LINKY =====",
            f"Celková doba výroby: {self.cas}",
            f"Hotové dveře: {hotove}",
            f"Zmetky: {zmetky}",
            f"Úspěšnost kontroly: {uspesnost:.1f} %",   # .1f = jedno desetinné místo
            "Prostoje robotů:",
        ]
        for robot in self.roboti:
            radky.append(f"  {robot.nazev}: {robot.prostoje}")
        return radky
    