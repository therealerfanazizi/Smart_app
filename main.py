import smart_app_controller
import weerstation
import localtemp

def mainmenu():
    while True:
        print(r"""
  _____  _    _  _____   ______  _____       _____  __  __      ___      _____  _______         ___      _____   _____  
 / ____|| |  | ||  __ \ |  ____||  __ \     / ____||  \/  |    /   \    |  __ \|__   __|       /   \    |  __ \ |  __ \ 
| (___  | |  | || |__) || |__   | |__) |   | (___  | \  / |   /  ^  \   | |__) |  | |         /  ^  \   | |__) || |__) |
 \___ \ | |  | ||  ___/ |  __|  |  _  /     \___ \ | |\/| |  /  /_\  \  |  _  /   | |        /  /_\  \  |  ___/ |  ___/ 
 ____) || |__| || |     | |____ | | \ \     ____) || |  | | /  _____  \ | | \ \   | |       /  _____  \ | |     | |     
|_____/  \____/ |_|     |______||_|  \_\   |_____/ |_|  |_|/__/     \__\|_|  \_\  |_|      /__/     \__\|_|     |_|     
                                                           |__|     |__|                   |__|     |__|                
                                                                                                                      """)
        print("")
        print("---=== Welkom bij de Slimme Huis App ===---")
        print("Kies uit de volgende applicaties:")
        print("1. Weer Data Systeem")
        print("2. Slimme Huis Regelaar")
        print("3. Live Weer Update")
        print("4. Afsluiten\n")
        keuze = input("Voer uw keuze in (1-4): ")

        if keuze == "1":
            weerstation.start_weer_systeem()
        elif keuze == "2":
            smart_app_controller.start_controller()
        elif keuze == "3":
            localtemp.toon_huidig_weer()
        elif keuze == "4":
            print("Bedankt voor het gebruik van onze app!")
            break
        else:
            print("Ongeldige invoer, probeer opnieuw")

if __name__ == "__main__":
    mainmenu()