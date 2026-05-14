from datetime import datetime, date
from auto import Auto


class Berles:

    def __init__(self, auto: Auto, datum: date | str, berlo_neve: str):
        self.auto = auto
        self.datum = datum
        self.berlo_neve = berlo_neve

    @property
    def auto(self) -> Auto:
        return self.__auto

    @auto.setter
    def auto(self, ertek: Auto):
        if not isinstance(ertek, Auto):
            raise ValueError(" \n \033[31m A bérléshez érvényes autót kell megadni. \033[0m ")
        self.__auto = ertek

    @property
    def datum(self) -> date:
        return self.__datum

    @datum.setter
    def datum(self, ertek: date | str):
        if isinstance(ertek, str):
            try:
                ertek = datetime.strptime(ertek, "%Y-%m-%d").date()
            except ValueError:
                raise ValueError(" \n \033[31m A dátum formátuma hibás. Helyes formátum: ÉÉÉÉ-HH-NN. \033[0m ")

        if not isinstance(ertek, date):
            raise ValueError("\n \033[31m Kérem érvényes dátumot adjon meg. \033[0m")

        if ertek < date.today():
            raise ValueError("\n \033[31m Múltbeli dátumra nem lehet bérlést rögzíteni. \033[0m")

        self.__datum = ertek

    @property
    def berlo_neve(self) -> str:
        return self.__berlo_neve

    @berlo_neve.setter
    def berlo_neve(self, ertek: str):
        if not ertek or not ertek.strip():
            raise ValueError(" \n \033[31m A bérlő neve nem lehet üres. \033[0m")
        self.__berlo_neve = ertek.strip()

    def ar(self) -> int:
        return self.auto.berleti_dij

    def __str__(self) -> str:
        return (
            f"{self.datum} | Autó ID: {self.auto.auto_id} | "
            f"{self.auto.rendszam} - {self.auto.tipus} | "
            f"Bérlő: {self.berlo_neve} | Ár: {self.ar()} Ft"
        )
