from abc import ABC, abstractmethod


class Auto(ABC):
    """Absztrakt alaposztály az autókhoz."""

    def __init__(self, auto_id: int, rendszam: str, tipus: str, berleti_dij: int):
        self.auto_id = auto_id
        self.rendszam = rendszam
        self.tipus = tipus
        self.berleti_dij = berleti_dij

    @property
    def auto_id(self) -> int:
        return self.__auto_id

    @auto_id.setter
    def auto_id(self, ertek: int):
        if not isinstance(ertek, int) or ertek <= 0:
            raise ValueError(" \n \033[31m Az autó ID-nak pozitív egész számnak kell lennie. \033[0m")
        self.__auto_id = ertek

    @property
    def rendszam(self) -> str:
        return self.__rendszam

    @rendszam.setter
    def rendszam(self, ertek: str):
        if not ertek or not ertek.strip():
            raise ValueError("\n \033[31m A rendszám nem lehet üres. \033[0m")
        self.__rendszam = ertek.strip().upper()

    @property
    def tipus(self) -> str:
        return self.__tipus

    @tipus.setter
    def tipus(self, ertek: str):
        if not ertek or not ertek.strip():
            raise ValueError(" \n \033[31m A típus nem lehet üres. \033[0m")
        self.__tipus = ertek.strip()

    @property
    def berleti_dij(self) -> int:
        return self.__berleti_dij

    @berleti_dij.setter
    def berleti_dij(self, ertek: int):
        if not isinstance(ertek, int) or ertek <= 0:
            raise ValueError("\n \033[31m A bérleti díjnak pozitív egész számnak kell lennie. \033[0m")
        self.__berleti_dij = ertek

    @abstractmethod
    def adatok(self) -> str:
        pass

    def __str__(self) -> str:
        return self.adatok()
