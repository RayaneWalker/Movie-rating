# Rapport de mini-projet : Movie Rating System (Python & Oracle)

**Module :** IBDA — 1re annee cycle d'Ingenieur (GI/SID/IA), ENIAD Berkane  
**Encadrant :** Pr. Houda BENHAR  

---

## 1. Objectif du projet

Developper une application console simple en **Python** connectee a une base de donnees **Oracle** (`oracledb`) permettant de consulter un catalogue de films, rechercher un film, ajouter de nouveaux films, attribuer des notes (de 1 a 5) et afficher le classement des films les mieux notes.

---

## 2. Conception de la base de donnees (MCD -> MLD -> Oracle SQL)

Le script `sql/init_db.sql` cree les 5 tables issues du MCD (`sql/MCD.txt`) et du MLD (`sql/MLD.txt`) :

- `FILM (id_film, titre, annee_sortie)`
- `GENRE (id_genre, libelle_genre)`
- `UTILISATEUR (id_utilisateur, nom_utilisateur, email)`
- `NOTE (id_note, valeur_note, commentaire, date_publication, id_film, id_utilisateur)` avec contrainte `CHECK (valeur_note BETWEEN 1 AND 5)`
- `APPARTIENT (id_film, id_genre)` avec cle primaire composee `(id_film, id_genre)`

Le script insere ensuite un jeu de donnees de test (5 genres, 5 films, 4 utilisateurs, 12 associations film-genre et 7 notes) valide par `COMMIT`.

---

## 3. Structure du code Python

Le projet reste volontairement simple et lisible :

- `Database/DatabaseConnection.py` : classe `DatabaseConnection` pour ouvrir la connexion Oracle, creer les curseurs, executer `commit()` / `rollback()` et fermer proprement la connexion.
- `main.py` : regroupe des fonctions simples et claires pour chaque fonctionnalite :
  - `afficher_menu()`
  - `afficher_tous_les_films(db)`
  - `rechercher_film(db)`
  - `ajouter_film(db)`
  - `evaluer_film(db)`
  - `films_mieux_notes(db)`
  - `main()`

---

## 4. Resultats obtenus et verification

Apres execution du script `sql/init_db.sql` et test complet du menu de `main.py` contre Oracle (`freepdb1`) :
- L'affichage des films liste correctement les films avec leurs genres.
- La recherche par mot-cle (`inter`) retourne `Interstellar (2014)`.
- L'ajout d'un film (`Dune`, `2021`) avec genres enregistre les donnees dans `FILM`, `GENRE` et `APPARTIENT` avec `COMMIT`.
- L'evaluation d'un film valide l'utilisateur, le film, la note entre `1` et `5`, et enregistre l'avis dans `NOTE`.
- Le classement affiche les films de la meilleure moyenne a la moins bonne calculee par Oracle (`AVG`, `GROUP BY`, `ORDER BY`).
