import requests

def hole_live_kurse():
    url = "https://api.frankfurter.app/latest"
    try:
        antwort = requests.get(url)
        #wir wandeln die Antwort von Text in ein Dictionary um:
        return antwort.json()["rates"]
        # Die Kurse liegen bei dieser API im Unter-Schlüssel "rates"
    except:
        return None
def hole_waehrungs_namen():
    url = "https://api.frankfurter.app/currencies"
    try:
        antwort = requests.get(url)
        return antwort.json()
    except:
        return None

kurse = hole_live_kurse()
namen = hole_waehrungs_namen()

if kurse is None:
    print("Das Programm kann ohne Wechselkurs nicht starten. Beende...")
else:
    #1. den Betrag als Zahl holen
    while True:
        while True:
            try:
                euro_betrag = float(input("wie viel Euro soll umgerechnet werden?"))
                break #bricht nur die kleine Beitragsschleife ab
            except ValueError:
                print("Bitte gib eine Zahl ein (z.B. 10.50)")

        # 2. die Währung als Text holen
        ziel_waehrung = input("in welche Währung? ").strip()
        ziel_kürzel = None

        # 3. Logik
        if ziel_waehrung.upper() in kurse:
            ziel_kürzel = ziel_waehrung.upper()
        else:
            for kürzel, voller_name in namen.items():
                if ziel_waehrung.lower() in voller_name.lower():
                    ziel_kürzel = kürzel
                    break
        if ziel_kürzel:
            ziel_wert = kurse[ziel_kürzel] * euro_betrag
            print(f"{euro_betrag} Euro entsprechen {round(ziel_wert, 2)} {namen[ziel_kürzel]} ({ziel_kürzel})")
        else:
            print(f"Die Währung '{ziel_waehrung}' konnte ich leider nicht finden.")

        Zusatz = input("noch eine Umrechnung? (ja/nein): ").lower()
        if Zusatz == "nein":
            print("Auf Wiedersehen")
            break #bricht die Hauptschleife ab








