from auto import Auto


class Szemelyauto(Auto):

    def __init__(self, auto_id: int, rendszam: str, tipus: str, berleti_dij: int, ferohelyek_szama: int):
        super().__init__(auto_id, rendszam, tipus, berleti_dij)
        self.ferohelyek_szama = ferohelyek_szama

    @property
    def ferohelyek_szama(self) -> int:
        return self.__ferohelyek_szama

    @ferohelyek_szama.setter
    def ferohelyek_szama(self, ertek: int):
        if not isinstance(ertek, int) or ertek <= 0:
            raise ValueError(" \n \033[31m A férőhelyek számának pozitív egész számnak kell lennie. \033[0m")
        self.__ferohelyek_szama = ertek

    def adatok(self) -> str:
        return (
            f"ID: {self.auto_id} | Személyautó | Rendszám: {self.rendszam} | "
            f"Típus: {self.tipus} | Díj: {self.berleti_dij} Ft/nap | "
            f"Férőhely: {self.ferohelyek_szama}"
        )
