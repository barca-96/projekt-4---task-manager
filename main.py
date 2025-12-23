"""
projekt_4.py: Čtvrtý projekt do Engeto Online Python Akademie
author: Barbora Tondrová
email: b.tondrova@centrum.cz
"""

ukoly = []

def hlavni_menu():
    running = True
    while running == True:
        print("Spráce úkolů - Hlavní menu")
        print("1. Přidat nový úkol")
        print("2. Zobrazit všechny úkoly")
        print("3. Odstranit úkol")
        print("4. Konec programu")
        
        volba = input("\nVyberte možnost (1-4): ")
        
        if volba == "1":
            pridat_ukol()
        elif volba == "2":
            zobrazit_ukoly()
        elif volba == "3":
            odstranit_ukol()
        elif volba == "4":
            print("\nKonec programu.")
            running = False
        else:
            print("\nNeplatná volba! Vyberte číslo 1-4.")

def pridat_ukol():
    print("\n" + "=" * 50)
    
    jmeno = ""
    while jmeno == "":
        jmeno = input("Zadejte název úkolu: ")
        if jmeno == "":
            print("Chyba: Název úkolu nemůže být prázdný. Zkuste znovu.")
    
    popis = ""
    while popis == "":
        popis = input("Zadejte popis úkolu: ")
        if popis == "":
            print("Chyba: Popis úkolu nemůže být prázdný nebo . Zkuste znovu.")
    
    novy_ukol = {}
    novy_ukol["nazev"] = jmeno
    novy_ukol["popis"] = popis
    
    ukoly.append(novy_ukol)
    print(f"\nÚkol '{jmeno}' byl přidán.")
    print("=" * 50)

def zobrazit_ukoly():
    print("\n" + "=" * 50)
    
    if len(ukoly) == 0:
        print("Žádné úkoly nejsou v seznamu.")
    else:
        print("Seznam úkolů:")
        i = 1
        for ukol in ukoly:
            print(f"\n{i}. {ukol['nazev']} - {ukol['popis']}")
            i = i + 1
    
    print("=" * 50)

def odstranit_ukol():
    print("\n" + "=" * 50)
    
    if len(ukoly) == 0:
        print("Žádné úkoly nejsou k odstranění.")
        print("=" * 50)
        return
    
    print("Seznam úkolů:")
    i = 1
    for ukol in ukoly:
        print(f"\n{i}. {ukol['nazev']} - {ukol['popis']}")
        i = i + 1
    
    ok = False
    while ok == False:
        try:
            cislo = int(input("\nZadejte číslo úkolu, který chcete odstranit: "))
            if cislo >= 1 and cislo <= len(ukoly):
                smazany_ukol = ukoly[cislo - 1]
                ukoly.pop(cislo - 1)
                print(f"\nÚkol '{smazany_ukol['nazev']}' byl odstraněn.")
                ok = True
            else:
                print(f"Chyba: Zadejte číslo mezi 1 a {len(ukoly)}.")
        except ValueError:
            print("Chyba: Zadejte prosím platné číslo.")
    
    print("=" * 50)

if __name__ == "__main__":
    hlavni_menu()
