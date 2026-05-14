from autokolcsonzo import Autokolcsonzo
from szemelyauto import Szemelyauto
from teherauto import Teherauto


def rendszer_letrehozasa() -> Autokolcsonzo:

    kolcsonzo = Autokolcsonzo("\033[32m GT.AUTO Autókölcsönző \033[0m")

    auto1 = Szemelyauto(1, "ABC-123", "Toyota Corolla", 12000, 5)
    auto2 = Szemelyauto(2, "DEF-456", "Suzuki Swift", 9000, 5)
    auto3 = Teherauto(3, "GHI-789", "Ford Transit", 18000, 1200)
    auto4 = Teherauto(4, "JKL-123", "Toyota Hilux", 18000, 600)

    kolcsonzo.auto_hozzaadasa(auto1)
    kolcsonzo.auto_hozzaadasa(auto2)
    kolcsonzo.auto_hozzaadasa(auto3)
    kolcsonzo.auto_hozzaadasa(auto4)

    # Előre betöltött bérlések.
    kolcsonzo.auto_berlese(1, "2026-08-25", "Kovács Péter")
    kolcsonzo.auto_berlese(2, "2026-09-25", "Nagy Anna")
    kolcsonzo.auto_berlese(3, "2026-08-26", "Tóth Béla")
    kolcsonzo.auto_berlese(4, "2026-10-27", "Szabó Kitti")

    return kolcsonzo
