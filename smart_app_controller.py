def start_controller():
    invoer_bestand = "huis_data.txt"
    uitvoer_bestand = "apparatuur_instellingen.txt"

    while True:
        print("\n---=== Slimme Huis Regelaar ===---")
        print("1. Toon aantal dagen in bestand")
        print("2. Bereken automatische instellingen")
        print("3. Wijzig een instelling")
        print("4. Terug naar hoofdmenu")
        keuze = input("\nSelecteer optie (1-4): ")

        if keuze == "1":
            dagen = tel_dagen(invoer_bestand)
            print(f"Aantal dagen in bestand: {dagen}")
        elif keuze == "2":
            bereken_automatisch(invoer_bestand, uitvoer_bestand)
        elif keuze == "3":
            wijzig_instelling(uitvoer_bestand)
        elif keuze == "4":
            break
        else:
            print("Ongeldige selectie")


def tel_dagen(bestandsnaam):
    try:
        with open(bestandsnaam, "r") as bestand:
            regels = bestand.readlines()
            return len(regels) - 1
    except FileNotFoundError:
        print("Bestand niet aanwezig")
        return 0


def bereken_automatisch(invoer_file, uitvoer_file):
    try:
        with open(invoer_file, "r") as file:
            alle_regels = file.readlines()
            data_regels = alle_regels[1:]
            resultaten = []

            for regel in data_regels:
                onderdelen = regel.strip().split()
                if len(onderdelen) < 5:
                    continue

                datum, personen, temp_instelling, temp_buiten, neerslag = onderdelen

                personen = int(personen)
                temp_instelling = float(temp_instelling)
                temp_buiten = float(temp_buiten)
                neerslag = float(neerslag)

                # CV ketel berekening
                temp_verschil = temp_instelling - temp_buiten
                if temp_verschil >= 20:
                    cv_stand = 100
                elif temp_verschil >= 10:
                    cv_stand = 50
                else:
                    cv_stand = 0

                # Ventilatie berekening
                ventilatie_stand = personen + 1
                if ventilatie_stand > 4:
                    ventilatie_stand = 4

                # Planten water geven
                water_geven = neerslag < 3

                resultaten.append(f"{datum};{cv_stand};{ventilatie_stand};{water_geven}\n")

        with open(uitvoer_file, "w") as file:
            file.writelines(resultaten)

        print(f"Automatische instellingen berekend voor {len(resultaten)} dagen")

    except FileNotFoundError:
        print("Invoerbestand niet gevonden!")


def wijzig_instelling(uitvoer_file):
    try:
        with open(uitvoer_file, "r") as file:
            instellingen = file.readlines()
    except FileNotFoundError:
        print("Uitvoerbestand niet gevonden")
        return

    if not instellingen:
        print("Geen instellingen beschikbaar")
        return

    print("\nBeschikbare datums:")
    for idx, instelling in enumerate(instellingen, 1):
        datum_deel = instelling.split(';')[0]
        print(f"{idx}. {datum_deel}")

    try:
        datum_keuze = int(input("\nKies datum nummer: ")) - 1
        if datum_keuze < 0 or datum_keuze >= len(instellingen):
            print("Ongeldige datum keuze")
            return
    except ValueError:
        print("Voer een geldig nummer in")
        return

    huidige = instellingen[datum_keuze].strip().split(';')
    datum, cv, vent, water = huidige

    print(f"\nHuidige instellingen voor {datum}:")
    print(f"1. CV Ketel: {cv}%")
    print(f"2. Ventilatie: Stand {vent}")
    print(f"3. Bewatering: {'AAN' if water == 'True' else 'UIT'}")

    systeem = input("\nKies systeem om te wijzigen (1-3): ")
    nieuwe_waarde = input("Nieuwe waarde: ")

    if systeem == "1":
        if nieuwe_waarde in ("0", "50", "100"):
            cv = nieuwe_waarde
        else:
            print("Ongeldige CV waarde")
            return
    elif systeem == "2":
        if nieuwe_waarde in ("1", "2", "3", "4"):
            vent = nieuwe_waarde
        else:
            print("Ongeldige ventilatie stand")
            return
    elif systeem == "3":
        if nieuwe_waarde.lower() in ("true", "false"):
            water = nieuwe_waarde.capitalize()
        else:
            print("Ongeldige bewateringswaarde")
            return
    else:
        print("Ongeldige systeemkeuze")
        return

    instellingen[datum_keuze] = f"{datum};{cv};{vent};{water}\n"

    with open(uitvoer_file, "w") as file:
        file.writelines(instellingen)

    print("Instelling succesvol bijgewerkt!")