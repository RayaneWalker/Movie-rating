-- ============================================================
-- Script SQL Oracle : Creation des tables et donnees de test
-- ============================================================

-- Decommenter ces lignes si vous devez recreer les tables :
-- DROP TABLE APPARTIENT;
-- DROP TABLE NOTE;
-- DROP TABLE FILM;
-- DROP TABLE GENRE;
-- DROP TABLE UTILISATEUR;

-- 1. Creation des tables
CREATE TABLE FILM (
    id_film      INT PRIMARY KEY,
    titre        VARCHAR2(255) NOT NULL,
    annee_sortie INT
);

CREATE TABLE GENRE (
    id_genre      INT PRIMARY KEY,
    libelle_genre VARCHAR2(100) NOT NULL UNIQUE
);

CREATE TABLE UTILISATEUR (
    id_utilisateur  INT PRIMARY KEY,
    nom_utilisateur VARCHAR2(100) NOT NULL,
    email           VARCHAR2(255) NOT NULL UNIQUE
);

CREATE TABLE NOTE (
    id_note          INT PRIMARY KEY,
    valeur_note      NUMBER(3, 2) NOT NULL CHECK (valeur_note BETWEEN 1 AND 5),
    commentaire      VARCHAR2(1000),
    date_publication DATE NOT NULL,
    id_film          INT NOT NULL,
    id_utilisateur   INT NOT NULL,
    CONSTRAINT fk_note_film FOREIGN KEY (id_film) REFERENCES FILM(id_film),
    CONSTRAINT fk_note_utilisateur FOREIGN KEY (id_utilisateur) REFERENCES UTILISATEUR(id_utilisateur)
);

CREATE TABLE APPARTIENT (
    id_film  INT NOT NULL,
    id_genre INT NOT NULL,
    PRIMARY KEY (id_film, id_genre),
    CONSTRAINT fk_appartient_film FOREIGN KEY (id_film) REFERENCES FILM(id_film),
    CONSTRAINT fk_appartient_genre FOREIGN KEY (id_genre) REFERENCES GENRE(id_genre)
);

-- 2. Donnees de test : GENRES
INSERT INTO GENRE (id_genre, libelle_genre) VALUES (1, 'Science-Fiction');
INSERT INTO GENRE (id_genre, libelle_genre) VALUES (2, 'Drame');
INSERT INTO GENRE (id_genre, libelle_genre) VALUES (3, 'Action');
INSERT INTO GENRE (id_genre, libelle_genre) VALUES (4, 'Thriller');
INSERT INTO GENRE (id_genre, libelle_genre) VALUES (5, 'Aventure');

-- 3. Donnees de test : FILMS
INSERT INTO FILM (id_film, titre, annee_sortie) VALUES (1, 'Inception', 2010);
INSERT INTO FILM (id_film, titre, annee_sortie) VALUES (2, 'Titanic', 1997);
INSERT INTO FILM (id_film, titre, annee_sortie) VALUES (3, 'Interstellar', 2014);
INSERT INTO FILM (id_film, titre, annee_sortie) VALUES (4, 'The Dark Knight', 2008);
INSERT INTO FILM (id_film, titre, annee_sortie) VALUES (5, 'Parasite', 2019);

-- 4. Donnees de test : UTILISATEURS
INSERT INTO UTILISATEUR (id_utilisateur, nom_utilisateur, email) VALUES (1, 'Alice', 'alice@example.com');
INSERT INTO UTILISATEUR (id_utilisateur, nom_utilisateur, email) VALUES (2, 'Bob', 'bob@example.com');
INSERT INTO UTILISATEUR (id_utilisateur, nom_utilisateur, email) VALUES (3, 'Mohamed', 'mohamed@example.com');
INSERT INTO UTILISATEUR (id_utilisateur, nom_utilisateur, email) VALUES (4, 'Sara', 'sara@example.com');

-- 5. Donnees de test : APPARTIENT (Film <-> Genre)
INSERT INTO APPARTIENT (id_film, id_genre) VALUES (1, 1);
INSERT INTO APPARTIENT (id_film, id_genre) VALUES (1, 3);
INSERT INTO APPARTIENT (id_film, id_genre) VALUES (1, 4);
INSERT INTO APPARTIENT (id_film, id_genre) VALUES (2, 2);
INSERT INTO APPARTIENT (id_film, id_genre) VALUES (2, 5);
INSERT INTO APPARTIENT (id_film, id_genre) VALUES (3, 1);
INSERT INTO APPARTIENT (id_film, id_genre) VALUES (3, 2);
INSERT INTO APPARTIENT (id_film, id_genre) VALUES (3, 5);
INSERT INTO APPARTIENT (id_film, id_genre) VALUES (4, 3);
INSERT INTO APPARTIENT (id_film, id_genre) VALUES (4, 4);
INSERT INTO APPARTIENT (id_film, id_genre) VALUES (5, 2);
INSERT INTO APPARTIENT (id_film, id_genre) VALUES (5, 4);

-- 6. Donnees de test : NOTES
INSERT INTO NOTE (id_note, valeur_note, commentaire, date_publication, id_film, id_utilisateur)
VALUES (1, 5.00, 'Excellent film !', DATE '2026-11-10', 1, 1);

INSERT INTO NOTE (id_note, valeur_note, commentaire, date_publication, id_film, id_utilisateur)
VALUES (2, 4.50, 'Tres bon concept et mise en scene.', DATE '2026-11-11', 1, 2);

INSERT INTO NOTE (id_note, valeur_note, commentaire, date_publication, id_film, id_utilisateur)
VALUES (3, 4.00, NULL, DATE '2026-11-12', 2, 3);

INSERT INTO NOTE (id_note, valeur_note, commentaire, date_publication, id_film, id_utilisateur)
VALUES (4, 5.00, 'Chef-doeuvre visuel et emotionnel.', DATE '2026-11-15', 3, 1);

INSERT INTO NOTE (id_note, valeur_note, commentaire, date_publication, id_film, id_utilisateur)
VALUES (5, 4.50, 'Bandes originales incroyables.', DATE '2026-11-18', 3, 4);

INSERT INTO NOTE (id_note, valeur_note, commentaire, date_publication, id_film, id_utilisateur)
VALUES (6, 5.00, 'Tension constante du debut a la fin.', DATE '2026-11-20', 4, 2);

INSERT INTO NOTE (id_note, valeur_note, commentaire, date_publication, id_film, id_utilisateur)
VALUES (7, 4.00, 'Critique sociale tres intelligente.', DATE '2026-12-01', 5, 3);

COMMIT;
