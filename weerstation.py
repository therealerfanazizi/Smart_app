def naar_fahrenheit(celsius_temp):
    return 32 + 1.8 * celsius_temp


def bereken_gevoelstemp(celsius, wind, luchtvocht):
    return celsius - (luchtvocht / 100) * wind


def maak_weer_advies(celsius, wind, luchtvocht):
    gevoel = bereken_gevoelstemp(celsius, wind, luchtvocht)

    if gevoel < 0 and wind > 10:
        return "Extreem koud met storm! Maximale verwarming nodig!"
    elif gevoel < 0 and wind <= 10:
        return "Erg koud! Zet verwarming aan op begane grond!"
    elif 0 <= gevoel < 10 and wind > 12:
        return "Koud en winderig! Verwarming aan en roosters dicht!"
    elif 0 <= gevoel < 10 and wind <= 12:
        return "Beetje koud, elektrische kachel aan beneden!"
    elif 10 <= gevoel < 22:
        return "Perfect weer, aangename temperatuur!"
    else:
        return "Warm weer! Airconditioning aanbevolen!"


def start_weer_systeem():
    while True:
        temperatuur_lijst = []
        print("\n---=== Weer Data Systeem ===---")
        print("1. Weer gegevens invoeren")
        print("2. Terug naar hoofdmenu")
        keuze = input("\nMaak uw keuze (1-2): ")

        if keuze == "1":
            for dag_nummer in range(1, 8):
                print(f"\n--- Dag {dag_nummer} ---")

                # Temperatuur invoer
                while True:
                    try:
                        temp_c = float(input("Temperatuur in Celsius: "))
                        if -50 <= temp_c <= 60:
                            temperatuur_lijst.append(temp_c)
                            break
                        else:
                            print("Voer een waarde tussen -50 en 60 in")
                    except:
                        print("Ongeldige invoer, gebruik cijfers")

                # Windsnelheid invoer
                while True:
                    try:
                        wind_ms = int(input("Windsnelheid in m/s: "))
                        if 0 <= wind_ms <= 150:
                            break
                        else:
                            print("Waarde tussen 0 en 150")
                    except:
                        print("Ongeldige invoer, gebruik cijfers")

                # Luchtvochtigheid invoer
                while True:
                    try:
                        luchtvocht = int(input("Luchtvochtigheid % (0-100): "))
                        if 0 <= luchtvocht <= 100:
                            break
                        else:
                            print("Waarde tussen 0 en 100%")
                    except:
                        print("Ongeldige invoer, gebruik cijfers")

                # Resultaten tonen
                temp_f = naar_fahrenheit(temp_c)
                advies = maak_weer_advies(temp_c, wind_ms, luchtvocht)
                gem_temp = sum(temperatuur_lijst) / len(temperatuur_lijst)

                print(f"\n Resultaat Dag {dag_nummer}:")
                print(f"   Temperatuur: {temp_c}°C ({temp_f:.1f}°F)")
                print(f"   Advies: {advies}")
                print(f"   Gemiddelde tot nu: {gem_temp:.1f}°C")
                print("-" * 40)

        elif keuze == "2":
            break
        else:
            print("Ongeldige keuze, kies 1 of 2")
            continue

        # Extra opties na 7 dagen
        if len(temperatuur_lijst) == 7:
            print("\n--- Extra Opties ---")
            print("1. Nieuwe meting starten")
            print("2. Toon alle temperaturen")
            print("3. Terug")
            extra_keuze = input("Keuze (1-3): ")

            if extra_keuze == "1":
                start_weer_systeem()
            elif extra_keuze == "2":
                print(f"Alle temperaturen: {temperatuur_lijst}")
            elif extra_keuze == "3":
                break
            else:
                print("Ongeldige keuze")