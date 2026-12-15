# Presentation des principales requetes SQL

Ce document presente les requetes SQL simples utilisees dans `main.py` avec la bibliotheque `oracledb`. Toutes les requetes d'insertion et de recherche utilisent des **parametres** (`:nom`).

---

## 1. Afficher tous les films avec leurs genres

Requete avec jointures externes (`LEFT JOIN`) entre `FILM`, `APPARTIENT` et `GENRE` :

```sql
SELECT f.id_film, f.titre, f.annee_sortie, g.libelle_genre
FROM FILM f
LEFT JOIN APPARTIENT a ON f.id_film = a.id_film
LEFT JOIN GENRE g ON a.id_genre = g.id_genre
ORDER BY f.id_film, g.libelle_genre;
```

---

## 2. Rechercher un film par titre ou mot-cle

Recherche insensible a la casse (`LOWER`) avec `LIKE` :

```sql
SELECT f.id_film, f.titre, f.annee_sortie, g.libelle_genre
FROM FILM f
LEFT JOIN APPARTIENT a ON f.id_film = a.id_film
LEFT JOIN GENRE g ON a.id_genre = g.id_genre
WHERE LOWER(f.titre) LIKE LOWER(:mot)
ORDER BY f.id_film, g.libelle_genre;
```

---

## 3. Ajouter un nouveau film et ses genres

1. Calculer le prochain identifiant avec `NVL(MAX(...), 0) + 1` :

```sql
SELECT NVL(MAX(id_film), 0) + 1 FROM FILM;
```

2. Inserer le film :

```sql
INSERT INTO FILM (id_film, titre, annee_sortie)
VALUES (:id, :titre, :annee);
```

3. Associer chaque genre dans `APPARTIENT` :

```sql
INSERT INTO APPARTIENT (id_film, id_genre)
VALUES (:id_film, :id_genre);
```

---

## 4. Evaluer un film

1. Lister les utilisateurs et les films disponibles :

```sql
SELECT id_utilisateur, nom_utilisateur FROM UTILISATEUR ORDER BY id_utilisateur;
SELECT id_film, titre, annee_sortie FROM FILM ORDER BY id_film;
```

2. Inserer la note (entre 1 et 5) et le commentaire facultatif dans `NOTE` :

```sql
SELECT NVL(MAX(id_note), 0) + 1 FROM NOTE;

INSERT INTO NOTE (id_note, valeur_note, commentaire, date_publication, id_film, id_utilisateur)
VALUES (:id_note, :note, :commentaire, SYSDATE, :id_film, :id_user);
```

---

## 5. Afficher les films les mieux notes

Calcul de la note moyenne et du nombre d'avis directement dans Oracle avec `JOIN`, `AVG`, `COUNT`, `GROUP BY` et `ORDER BY` :

```sql
SELECT f.id_film,
       f.titre,
       f.annee_sortie,
       ROUND(AVG(n.valeur_note), 2) AS moyenne,
       COUNT(n.id_note) AS nb_notes
FROM FILM f
JOIN NOTE n ON f.id_film = n.id_film
GROUP BY f.id_film, f.titre, f.annee_sortie
ORDER BY moyenne DESC, nb_notes DESC;
```
