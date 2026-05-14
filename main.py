from adatok import rendszer_letrehozasa


def auto_id_bekerese() -> int:
    try:
        return int(input("\nAdja meg az autó ID azonosítóját: "))
    except ValueError:
        raise ValueError("\nAz autó ID csak egész szám lehet.")


def autok_megjelenitese(kolcsonzo):
    print("\nAutók:")
    for auto in kolcsonzo.autok_listazasa():
        print(auto)


def berlesek_megjelenitese(kolcsonzo):
    print("\nAktuális bérlések:")

    berlesek = kolcsonzo.berlesek_listazasa()

    if not berlesek:
        print("\033[33m Nincs aktuális bérlés.\033[0m")
        return

    for index, berles in enumerate(berlesek, start=1):
        print(f"{index}. {berles}")


def auto_berlese_menu(kolcsonzo):
    try:
        autok_megjelenitese(kolcsonzo)

        auto_id = auto_id_bekerese()
        datum = input("\nAdja meg a bérlés dátumát (ÉÉÉÉ-HH-NN) formátumban: ")
        berlo_neve = input("\nAdja meg a bérlő nevét: ")

        ar = kolcsonzo.auto_berlese(auto_id, datum, berlo_neve)
        print(f"\nSikeres bérlés. Fizetendő összeg: {ar} Ft")

    except ValueError as hiba:
        print(f"\n \033[31m Hiba: {hiba} \033[0m")


def berles_lemondasa_menu(kolcsonzo):
    try:
        berlesek_megjelenitese(kolcsonzo)

        auto_id = auto_id_bekerese()
        datum = input("\nAdja meg a lemondandó bérlés dátumát (ÉÉÉÉ-HH-NN) formátumban: ")

        kolcsonzo.berles_lemondasa(auto_id, datum)
        print("\nA bérlés sikeresen lemondva, az foglalás összegét visszautaljuk a befizető számlájára.")

    except ValueError as hiba:
        print(f"\n \033[31m Hiba: {hiba} \033[0m ")


def menu():
    kolcsonzo = rendszer_letrehozasa()

    while True:
        print("\n===============================")
        print(f"--- {kolcsonzo.nev} ---")
        print("===============================")
        print("\n1. Autók listázása")
        print("2. Autó bérlése")
        print("3. Bérlés lemondása")
        print("4. Bérlések listázása")
        print("0. Kilépés")
        print("\n===============================")

        valasztas = input("\nKérem válasszon a fentebbi menüpontok közül: ")

        if valasztas == "1":
            autok_megjelenitese(kolcsonzo)
        elif valasztas == "2":
            auto_berlese_menu(kolcsonzo)
        elif valasztas == "3":
            berles_lemondasa_menu(kolcsonzo)
        elif valasztas == "4":
            berlesek_megjelenitese(kolcsonzo)
        elif valasztas == "0":
            print("\nViszont látásra!")
            break
        else:
            print("\n \033[31m Hibás menüpont. Próbálja újra. \033[0m ")


if __name__ == "__main__":
    menu()
