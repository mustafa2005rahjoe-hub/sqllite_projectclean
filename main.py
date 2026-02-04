from database import init_db, save_score, load_scores, delete_score


def main():
    # 1) Datenbank initialisieren
    init_db()

    print("--- Willkommen beim Scoreboard ---")

    while True:
        print("\nOptionen:")
        print("1) Score speichern")
        print("2) Alle Scores anzeigen")
        print("3) Top 3 Scores anzeigen")
        print("4) Score löschen")
        print("5) Beenden")

        wahl = input("\nWas möchtest du tun? ")

        if wahl == "1":
            name = input("Name: ")
            score = input("Score: ")
            if save_score(name, score):
                print(f"Gespeichert: {name} mit {score} Punkten.")

        elif wahl == "2":
            print("\n--- Alle Scores ---")
            scores = load_scores()
            if not scores:
                print("Noch keine Daten vorhanden.")
            for name, score in scores:
                print(f"{name}: {score}")

        elif wahl == "3":
            print("\n--- Top 3 Scores ---")
            scores = load_scores(limit=3)
            if not scores:
                print("Noch keine Daten vorhanden.")
            for i, (name, score) in enumerate(scores, 1):
                print(f"{i}. {name}: {score}")

        elif wahl == "4":
            name = input("Welchen Namen möchtest du löschen? ")
            delete_score(name)
            print(f"Einträge für {name} wurden gelöscht.")

        elif wahl == "5":
            print("Auf Wiedersehen!")
            break
        else:
            print("Ungültige Wahl. Bitte versuche es erneut.")


if __name__ == "__main__":
    main()
