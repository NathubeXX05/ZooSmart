import os
import sqlite3
import logging

logger = logging.getLogger(__name__)

# statuts possibles pour un animal
STATUS_HEALTHY = "SAIN"
STATUS_SICK = "MALADE"
STATUS_CRITICAL = "CRITIQUE"
STATUS_RECOVERING = "CONVALESCENT"
STATUS_QUARANTINE = "QUARANTAINE"
STATUS_DECEASED = "DÉCÉDÉ"


class ZooSmartDB:

    def __init__(self):
        # chemin vers la db, relatif au fichier
        self.db_path = os.path.join(os.path.dirname(__file__), "zoosmart.db")

    def _get_connection(self):
        conn = sqlite3.connect(self.db_path, timeout=20.0)
        conn.row_factory = sqlite3.Row
        return conn

    # mappe les colonnes fr -> clés en anglais pour le reste de l'app
    def _map_animal(self, row):
        d = dict(row)
        d["name"] = d.get("nom")
        d["species"] = d.get("espece")
        d["subspecies"] = d.get("sous_espece")
        d["section"] = d.get("section")
        d["enclosure"] = d.get("enclos")
        d["age"] = d.get("age")
        d["sex"] = d.get("sexe")
        d["status"] = d.get("statut_sante")
        d["weight_kg"] = d.get("poids_kg")
        d["arrival_date"] = d.get("date_arrivee")
        d["origin"] = d.get("origine")
        d["microchip_id"] = d.get("id_puce")
        d["notes"] = d.get("notes")
        d["photo"] = d.get("photo")
        return d

    def get_animals(self, species=None, section=None, status=None, search=None):
        q = "SELECT * FROM Animaux WHERE 1=1"
        params = []

        if species:
            q += " AND espece = ?"
            params.append(species)
        if section:
            q += " AND section = ?"
            params.append(section)
        if status:
            q += " AND statut_sante = ?"
            params.append(status)
        if search:
            q += " AND (nom LIKE ? OR espece LIKE ?)"
            params.extend([f"%{search}%", f"%{search}%"])

        try:
            with self._get_connection() as conn:
                rows = conn.cursor().execute(q, params).fetchall()
                return [self._map_animal(r) for r in rows]
        except sqlite3.Error as e:
            logger.error(f"get_animals: {e}")
            return []

    def get_animal(self, animal_id):
        try:
            with self._get_connection() as conn:
                row = conn.execute("SELECT * FROM Animaux WHERE id = ?", (animal_id,)).fetchone()
                return self._map_animal(row) if row else None
        except Exception as e:
            print(f"[db] get_animal failed: {e}")
            return None

    # alias pour compat avec l'ancien nom
    get_animal_detail = get_animal

    def get_species(self):
        try:
            with self._get_connection() as conn:
                rows = conn.execute("SELECT DISTINCT espece FROM Animaux ORDER BY espece").fetchall()
                return [r["espece"] for r in rows]
        except Exception as e:
            print(e)
            return []

    def get_sections(self):
        # TODO: peut-être filtrer les sections vides un jour
        try:
            with self._get_connection() as conn:
                rows = conn.execute("SELECT DISTINCT section FROM Animaux ORDER BY section").fetchall()
                return [r["section"] for r in rows]
        except Exception as e:
            print(e)
            return []

    def get_alerts(self, animal_id):
        try:
            with self._get_connection() as conn:
                rows = conn.execute(
                    "SELECT * FROM Alertes WHERE id_animal = ? ORDER BY date DESC", (animal_id,)
                ).fetchall()
                return [dict(r) for r in rows]
        except sqlite3.Error as e:
            logger.error(f"get_alerts: {e}")
            return []

    def get_medical_history(self, animal_id):
        try:
            with self._get_connection() as conn:
                rows = conn.execute(
                    "SELECT * FROM Historique_Medical WHERE id_animal = ? ORDER BY date DESC",
                    (animal_id,)
                ).fetchall()
                return [dict(r) for r in rows]
        except Exception as e:
            print(f"[db] historique: {e}")
            return []

    def get_vital_signs(self, animal_id):
        try:
            with self._get_connection() as conn:
                row = conn.execute(
                    "SELECT * FROM Signes_Vitaux WHERE id_animal = ? ORDER BY mesure_at DESC LIMIT 1",
                    (animal_id,)
                ).fetchone()
                if not row:
                    return {}
                d = dict(row)
                return {
                    "temperature_c": d.get("temperature_c"),
                    "heart_rate_bpm": d.get("frequence_cardiaque_bpm"),
                    "weight_kg": d.get("poids_kg"),
                    "measured_at": d.get("mesure_at")
                }
        except Exception as e:
            print(f"[db] vital signs: {e}")
            return {}

    def get_dashboard_stats(self):
        stats = {
            "total": 0, "healthy": 0, "sick": 0,
            "critical": 0, "quarantine": 0, "recovering": 0,
            "alerts_total": 0
        }

        status_map = {
            STATUS_HEALTHY: "healthy",
            STATUS_SICK: "sick",
            STATUS_CRITICAL: "critical",
            STATUS_QUARANTINE: "quarantine",
            STATUS_RECOVERING: "recovering",
        }

        try:
            with self._get_connection() as conn:
                row = conn.execute("SELECT COUNT(*) FROM Animaux").fetchone()
                if row:
                    stats["total"] = row[0]

                for status, count in conn.execute("SELECT statut_sante, COUNT(*) FROM Animaux GROUP BY statut_sante"):
                    key = status_map.get(status)
                    if key:
                        stats[key] = count

                res = conn.execute("SELECT COUNT(*) FROM Alertes").fetchone()
                if res:
                    stats["alerts_total"] = res[0]

        except sqlite3.Error as e:
            logger.error(f"dashboard stats: {e}")

        return stats
