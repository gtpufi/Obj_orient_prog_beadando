from auto import Auto
from berles import Berles


class Autokolcsonzo:

    def __init__(self, nev: str):
        self.nev = nev
        self.__autok = []
        self.__berlesek = []

    @property
    def nev(self) -> str:
        return self.__nev

    @nev.setter
    def nev(self, ertek: str):
        if not ertek or not ertek.strip():
            raise ValueError("\n A kölcsönző neve nem lehet üres.")
        self.__nev = ertek.strip()

    @property
    def autok(self) -> list:
        return self.__autok.copy()

    @property
    def berlesek(self) -> list:
        return self.__berlesek.copy()

    def auto_hozzaadasa(self, auto: Auto):
        if not isinstance(auto, Auto):
            raise ValueError("\nCsak Auto típusú objektum adható hozzá.")

        if self.auto_keresese_id_alapjan(auto.auto_id) is not None:
            raise ValueError("\nIlyen ID-val már létezik autó.")

        if self.auto_keresese_rendszam_alapjan(auto.rendszam) is not None:
            raise ValueError("\nIlyen rendszámú autó már létezik.")

        self.__autok.append(auto)

    def auto_keresese_id_alapjan(self, auto_id: int) -> Auto | None:
        for auto in self.__autok:
            if auto.auto_id == auto_id:
                return auto
        return None

    def auto_keresese_rendszam_alapjan(self, rendszam: str) -> Auto | None:
        rendszam = rendszam.strip().upper()
        for auto in self.__autok:
            if auto.rendszam == rendszam:
                return auto
        return None

    def auto_elerheto(self, auto_id: int, datum) -> bool:
        for berles in self.__berlesek:
            if berles.auto.auto_id == auto_id and str(berles.datum) == str(datum):
                return False
        return True

    def auto_berlese(self, auto_id: int, datum: str, berlo_neve: str) -> int:
        auto = self.auto_keresese_id_alapjan(auto_id)

        if auto is None:
            raise ValueError("\nNincs ilyen ID-val rendelkező autó.")

        uj_berles = Berles(auto, datum, berlo_neve)

        if not self.auto_elerheto(auto.auto_id, uj_berles.datum):
            raise ValueError("\nEz az autó ezen a napon már foglalt.")

        self.__berlesek.append(uj_berles)
        return uj_berles.ar()

    def berles_lemondasa(self, auto_id: int, datum: str) -> bool:
        torlendo_berles = None

        for berles in self.__berlesek:
            if berles.auto.auto_id == auto_id and str(berles.datum) == datum:
                torlendo_berles = berles
                break

        if torlendo_berles is None:
            raise ValueError("\n \033[31m Nem található ilyen bérlés. \033[0m")

        self.__berlesek.remove(torlendo_berles)
        return True

    def berlesek_listazasa(self) -> list:
        return self.__berlesek.copy()

    def autok_listazasa(self) -> list:
        return self.__autok.copy()
