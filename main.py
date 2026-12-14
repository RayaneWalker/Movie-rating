import oracledb
from Database.DatabaseConnection import DatabaseConnection


def afficher_menu():
    print("\nMOVIE RATING SYSTEM")
    print("1. Afficher tous les films")
    print("2. Rechercher un film")
    print("3. Ajouter un nouveau film")
    print("4. Evaluer un film")
    print("5. Afficher les films les mieux notes")
    print("0. Quitter")


def main():
    db = DatabaseConnection()
    try:
        db.connect()
        while True:
            afficher_menu()
            choix = input("Votre choix : ").strip()

            if choix == "1":
                print("-> Afficher tous les films")
                afficherFilms(db)
            elif choix == "2":
                print("-> Rechercher un film")
            elif choix == "3":
                print("-> Ajouter un nouveau film")
            elif choix == "4":
                print("-> Evaluer un film")
            elif choix == "5":
                print("-> Afficher les films les mieux notes")
            elif choix == "0":
                print("Fermeture de la connexion...")
                break
            else:
                print("Choix invalide, veuillez reessayer.")
    except oracledb.Error as err:
        print("Erreur Oracle :", err)
    finally:
        db.close()

def afficherFilms(db):
    cur = db.cursor()
    try:
        sql = """
            SELECT f.id_film,
                   f.titre,
                   f.annee_sortie,
                   LISTAGG(g.libelle_genre, ', ') WITHIN GROUP (ORDER BY g.libelle_genre) AS genres
            FROM FILM f
            LEFT JOIN APPARTIENT a ON f.id_film = a.id_film
            LEFT JOIN GENRE g ON a.id_genre = g.id_genre
            GROUP BY f.id_film, f.titre, f.annee_sortie
            ORDER BY f.id_film
        """
        cur.execute(sql)
        rows = cur.fetchall()

        if not rows:
            print("Aucun film enregistre dans la base.")
            return

        print("\n--- LISTE DES FILMS ---")
        for id_film, titre, annee, genres in rows:
            print(f"{id_film}. {titre} ({annee}) | Genres : {genres or 'Aucun'}")
    finally:
        cur.close()

if __name__ == "__main__":
    main()