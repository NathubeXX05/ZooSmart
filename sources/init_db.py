import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "db", "zoosmart.db")


def init_zoo_db():
    print(f"init db: {DB_PATH}")

    if not os.path.exists("db"):
        os.makedirs("db")

    # repart de zéro à chaque fois
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    sql_script = """
    PRAGMA foreign_keys = ON;

    CREATE TABLE Animaux (
        id              INTEGER PRIMARY KEY AUTOINCREMENT,
        nom             TEXT NOT NULL,
        espece          TEXT NOT NULL,
        sous_espece     TEXT,
        section         TEXT,
        enclos          TEXT,
        age             INTEGER,
        sexe            TEXT CHECK (sexe IN ('M', 'F', 'I')),
        poids_kg        REAL,
        statut_sante    TEXT,
        date_arrivee    TEXT,
        origine         TEXT,
        id_puce         TEXT UNIQUE,
        notes           TEXT,
        photo           TEXT,
        maladie_actuelle TEXT,
        recommandation_soin TEXT,
        tutoriel_url    TEXT
    );

    CREATE TABLE Alertes (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        id_animal   INTEGER NOT NULL REFERENCES Animaux(id) ON DELETE CASCADE,
        niveau      TEXT NOT NULL CHECK (niveau IN ('INFO', 'ATTENTION', 'CRITIQUE')),
        message     TEXT NOT NULL,
        date        TEXT DEFAULT (datetime('now')),
        auteur      TEXT
    );

    CREATE TABLE Historique_Medical (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        id_animal   INTEGER NOT NULL REFERENCES Animaux(id) ON DELETE CASCADE,
        date        TEXT NOT NULL,
        type        TEXT NOT NULL,
        description TEXT,
        veterinaire TEXT
    );

    CREATE TABLE Signes_Vitaux (
        id                      INTEGER PRIMARY KEY AUTOINCREMENT,
        id_animal               INTEGER NOT NULL REFERENCES Animaux(id) ON DELETE CASCADE,
        temperature_c           REAL,
        frequence_cardiaque_bpm INTEGER,
        poids_kg                REAL,
        mesure_at               TEXT DEFAULT (datetime('now'))
    );
    """

    try:
        cursor.executescript(sql_script)
        conn.commit()
        print("base créée !")
    except sqlite3.Error as e:
        print(f"erreur: {e}")
    finally:
        conn.close()


if __name__ == "__main__":
    init_zoo_db()
