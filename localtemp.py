def toon_huidig_weer():
    import requests

    steden = {
        "1": {"naam": "Utrecht", "lat": 52.0908, "lon": 5.1222},
        "2": {"naam": "Amsterdam", "lat": 52.374, "lon": 4.8897},
        "3": {"naam": "Rotterdam", "lat": 51.9225, "lon": 4.4792}
    }

    while True:
        print("\n---=== Live Weer Update ===---")
        print("Kies een stad voor actueel weer:")
        for key, stad in steden.items():
            print(f"{key}. {stad['naam']}")
        print("4. Terug naar hoofdmenu")

        keuze = input("\nUw keuze (1-4): ")

        if keuze == "4":
            break

        if keuze in steden:
            gekozen_stad = steden[keuze]
            try:
                url = "https://api.open-meteo.com/v1/forecast"
                parameters = {
                    "latitude": gekozen_stad["lat"],
                    "longitude": gekozen_stad["lon"],
                    "current": "temperature_2m,wind_speed_10m,relative_humidity_2m",
                    "timezone": "Europe/Amsterdam",
                }

                response = requests.get(url, params=parameters, timeout=10)
                gegevens = response.json()

                huidig = gegevens.get('current', {})
                temp = huidig.get('temperature_2m', 'Niet beschikbaar')
                wind = huidig.get('wind_speed_10m', 'Niet beschikbaar')
                luchtvocht = huidig.get('relative_humidity_2m', 'Niet beschikbaar')

                print(f"\n Actueel weer in {gekozen_stad['naam']}:")
                print(f"   Temperatuur: {temp}°C")
                print(f"   Windsnelheid: {wind} m/s")
                print(f"   Luchtvochtigheid: {luchtvocht}%")

            except Exception:
                print("Kon weerdata niet ophalen. Controleer internetverbinding.")
        else:
            print("Ongeldige stad keuze")