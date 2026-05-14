from auto import Auto


class Teherauto(Auto):

    def __init__(self, auto_id: int, rendszam: str, tipus: str, berleti_dij: int, teherbiras_kg: int):
        super().__init__(auto_id, rendszam, tipus, berleti_dij)
        self.teherbiras_kg = teherbiras_kg

    @property
    def teherbiras_kg(self) -> int:
        return self.__teherbiras_kg

    @teherbiras_kg.setter
    def teherbiras_kg(self, ertek: int):
        if not isinstance(ertek, int) or ertek <= 0:
            raise ValueError(" \n \033[31m A teherbírásnak pozitív egész számnak kell lennie. \033[0m")
        self.__teherbiras_kg = ertek

    def adatok(self) -> str:
        return (
            f"ID: {self.auto_id} | Teherautó | Rendszám: {self.rendszam} | "
            f"Típus: {self.tipus} | Díj: {self.berleti_dij} Ft/nap | "
            f"Teherbírás: {self.teherbiras_kg} kg"
        )
