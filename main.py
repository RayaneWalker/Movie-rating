import oracledb
from Database.DatabaseConnection import DatabaseConnection


def afficher_menu():
    print("\n================================")
    print("      MOVIE RATING SYSTEM")
    print("================================")
    print("1. Afficher tous les films")
    print("2. Rechercher un film")
    print("3. Ajouter un nouveau film")
    print("4. Evaluer un film")
    print("5. Afficher les films les mieux notes")
    print("0. Quitter")
    print("================================")

# Lister les films (Donner juste la commande sql a cette fonction et il va afficher tout)
def afficher_liste_films(rows):
    films = {}

    for id, titre, annee, genre in rows:
        if id not in films:
            films[id] = [titre, annee, []]

        if genre:
            films[id][2].append(genre)

    for id, info in films.items():
        print(id, info[0], info[1], ", ".join(info[2]) or "Aucun")

# Recupurer tout les film de la base de donnee
def afficher_tous_les_films(db):
    cur = db.cursor()
    try:
        cur.execute("""
            SELECT f.id_film, f.titre, f.annee_sortie, g.libelle_genre
            FROM FILM f
            LEFT JOIN APPARTIENT a ON f.id_film = a.id_film
            LEFT JOIN GENRE g ON a.id_genre = g.id_genre
            ORDER BY f.id_film, g.libelle_genre
        """)

        rows = cur.fetchall()

        if rows:
            afficher_liste_films(rows)
        else:
            print("Aucun film enregistre dans la base.")
    finally:
        cur.close()

# Recherche d'un film
def rechercher_film(db):
    mot = input("Entrez un titre : ").strip()

    if not mot:
        print("Mot-cle obligatoire.")
        return

    cur = db.cursor()
    try:
        cur.execute("""
            SELECT f.id_film, f.titre, f.annee_sortie, g.libelle_genre
            FROM FILM f
            LEFT JOIN APPARTIENT a ON f.id_film = a.id_film
            LEFT JOIN GENRE g ON a.id_genre = g.id_genre
            WHERE LOWER(f.titre) LIKE LOWER(:mot)
            ORDER BY f.id_film, g.libelle_genre
        """, {"mot": f"%{mot}%"})

        rows = cur.fetchall()

        if rows:
            afficher_liste_films(rows)
        else:
            print("Aucun film trouve.")

    finally:
        cur.close()

def ajouter_film(db): # I'll leave this to you
    pass

def evaluer_film(db):
    pass

def films_mieux_notes(db):
    pass

def main():
    db = DatabaseConnection()
    try:
        db.connect()
        while True:
            afficher_menu()
            choix = input("Votre choix : ").strip()

            if choix == "1":
                afficher_tous_les_films(db)
            elif choix == "2":
                rechercher_film(db)
            elif choix == "3":
                ajouter_film(db)
            elif choix == "4":
                evaluer_film(db)
            elif choix == "5":
                films_mieux_notes(db)
            elif choix == "0":
                print("Fermeture de la connexion...")
                break
            else:
                print("Choix invalide, veuillez reessayer.")
    except oracledb.Error as err:
        print("Erreur Oracle :", err)
    except KeyboardInterrupt:
        print("\nArret du programme...")
    finally:
        db.close()


if __name__ == "__main__":
    main()
