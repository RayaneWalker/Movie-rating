# Movie Rating System (Python & Oracle Database)

A console-based movie management and rating application built with **Python** and **Oracle Database** as part of the **IBDA** mini-project at **École Nationale de l'Intelligence Artificielle et du Digital (ENSIAD), Berkane** (Academic Year 2026/2027, supervised by Pr. Houda Benhar).

## Overview

The application allows users to browse a movie catalog, search by title or keyword, add new movies with genres, submit ratings (1–5) and optional comments as a selected user, and view top-rated movies ranked by average score computed directly in Oracle[cite: 1, 3, 4].

## Database Design (MCD & MLD)

Based on the conceptual model (`FILM`, `GENRE`, `UTILISATEUR`, `NOTE`, and associations `APPARTIENT`, `CONCERNE`, `ÉMET`), the relational schema includes[cite: 2]:

- **`FILM`** (`id_film`, `titre`, `annee_sortie`, ...): Stores movie records[cite: 2].
- **`GENRE`** (`id_genre`, `libelle_genre`): Stores movie genres[cite: 2].
- **`APPARTIENT` / Film–Genre junction** (`id_film`, `id_genre`): Links movies to one or more genres[cite: 2, 3].
- **`UTILISATEUR`** (`id_utilisateur`, `nom_utilisateur`, `email`): Stores registered users[cite: 2].
- **`NOTE`** (`id_note`, `valeur_note`, `commentaire`, `date_publication`, `id_film`, `id_utilisateur`): Stores user ratings (`1` to `5`), optional comments, publication dates, and references to the rated movie and user[cite: 2, 3].

## Features

1. **Afficher tous les films** — Lists stored movies with ID, title, release year, and genres[cite: 3].
2. **Rechercher un film** — Searches movies by title or keyword using parameterized SQL queries[cite: 3, 4].
3. **Ajouter un nouveau film** — Adds a new movie along with its release year and genre(s)[cite: 3].
4. **Évaluer un film** — Lets a user pick their `id_utilisateur`, select a movie, enter a rating between `1` and `5` with an optional comment, and save it to `NOTE`[cite: 3, 4].
5. **Afficher les films les mieux notés** — Ranks movies from highest to lowest average rating using SQL aggregation (`AVG`, `GROUP BY`, `ORDER BY`, `JOIN`)[cite: 2, 3].
6. **Quitter** — Closes database cursors and connections cleanly before exiting[cite: 3, 4].

## Project Structure

```text
.
├── sql/
│   ├── schema_and_seed.sql    # DDL table/constraint definitions & test dataset
│   └── queries.sql            # Key SQL queries (search, joins, ranking)
├── src/
│   └── main.py                # Modular Python CLI application using `oracledb`
├── docs/
│   └── report.md              # Short project report & SQL summary
├── screenshots/               # Console execution screenshots
└── README.md
