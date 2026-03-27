import sqlite3
import os

# Chemin robuste
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "db", "zoosmart.db")


def insert_sample_data():
    """Remplit la base de données avec des descriptions et des espèces mappées sur les modèles 3D."""
    if not os.path.exists(DB_PATH):
        print("Erreur : La base n'existe pas. Lancez d'abord init_db.py")
        return

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Nettoyage
    cursor.execute("DELETE FROM Animaux")
    cursor.execute("DELETE FROM Alertes")
    cursor.execute("DELETE FROM Historique_Medical")

    # 1. Insertion d'animaux avec de véritables pathologies et protocoles vétérinaires
    animaux = [
        ('Simba', 'Lion', 'Panthera leo', 'Savane', 'S-01', 5, 'M', 190.0, 'MALADE', '2021-03-15', 'Afrique du Sud', '982000411234567', 
         "Boiterie modérée, perte d'appétit constatée depuis 48h.", None,
         "Calicivirose féline majeure", 
         "Administration d'antibiotiques à large spectre (Amoxicilline) et réhydratation par voie sous-cutanée. Isolement préventif.",
         "https://www.merckvetmanual.com/cat-owners/disorders-of-the-mouth-in-cats/stomatitis-in-cats"),
        
        ('Nala', 'Lion', 'Panthera leo', 'Savane', 'S-01', 4, 'F', 130.0, 'MALADE', '2022-01-20', 'Zimbabwe', '982000411234570',
         "Problèmes neurologiques légers et fièvre intermittente.", None,
         "Toxoplasmose systémique",
         "Traitement continu de 4 semaines à la Clindamycine (12.5 mg/kg toutes les 12h). Surveillance stricte de la fonction hépatique.",
         "https://www.vet.cornell.edu/departments-centers-and-institutes/cornell-feline-health-center/health-information/feline-health-topics/toxoplasmosis-cats"),
        
        ('Koko', 'Gorille', 'Gorilla beringei', 'Primates', 'P-05', 12, 'M', 180.0, 'CRITIQUE', '2017-09-10', 'Rwanda', '982000411234571',
         "Apathie sévère, signes de déshydratation et diarrhée aiguë.", None,
         "Shigellose (Dysenterie bacillaire du primate)",
         "Fluidothérapie agressive d'urgence. Injection intraveineuse d'Enrofloxacine. Isolement strict (Zoonose).",
         "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7149065/"),

        ('Dumbo', 'Éléphant', 'Loxodonta africana', 'Savane', 'S-10', 25, 'M', 4500.0, 'MALADE', '2015-05-10', 'Kenya', '982000411234580',
         "Inflammation grave de la sole plantaire antérieure droite.", None,
         "Pododermatite chronique (Maladie des pieds de l'éléphant)",
         "Parage curatif des ongles et de la sole affectée. Bains de pieds quotidiens à base de sulfate de cuivre et d'iode.",
         "https://www.merckvetmanual.com/management-and-nutrition/management-of-elephants/health-problems-in-elephants"),
        
        ('Melman', 'Girafe', 'Giraffa camelopardalis', 'Savane', 'S-12', 7, 'M', 800.0, 'MALADE', '2019-11-22', 'Tanzanie', '982000411234581', 
         "Raideur cervicale et difficultés à s'alimenter en hauteur.", None,
         "Ostéodystrophie nutritionnelle",
         "Injections d'anti-inflammatoires non stéroïdiens (AINS) - Meloxicam. Supplémentation massive en calcium et phosphore.",
         "https://www.merckvetmanual.com/generalized-conditions/nutritional-diseases/nutritional-osteodystrophies")
    ]

    cursor.executemany("""
    INSERT INTO Animaux (nom, espece, sous_espece, section, enclos, age, sexe, poids_kg, statut_sante, date_arrivee, origine, id_puce, notes, photo, maladie_actuelle, recommandation_soin, tutoriel_url)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, animaux)

    # 2. Alertes
    alertes = [
        (1, 'INFO', 'Rappel vaccinal prévu.', '2026-03-20', 'Dr. Martin'),
        (2, 'ATTENTION', 'Toux observée.', '2026-03-24', 'Paul'),
        (3, 'CRITIQUE', 'NIVEAU OXYGÈNE BAS.', '2026-03-25', 'SYSTÈME_AUTO'),
    ]

    cursor.executemany("INSERT INTO Alertes (id_animal, niveau, message, date, auteur) VALUES (?, ?, ?, ?, ?)", alertes)

    conn.commit()
    conn.close()
    print("Base de données mise à jour avec les espèces compatibles 3D !")

if __name__ == "__main__":
    insert_sample_data()
