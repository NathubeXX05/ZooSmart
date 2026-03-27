import webbrowser
import tkinter as tk
from tkinter import Toplevel, ttk

from db.db import ZooSmartDB
from ui.theme import (
    BG_DEEP, BG_PANEL, BG_CARD, BG_CARD_ALT,
    ACCENT, ACCENT_DARK, TEXT_PRIMARY, TEXT_SECONDARY, TEXT_DIM, TEXT_WHITE,
    HEALTH_SAIN, HEALTH_CRITICAL, BLUE_LIGHT
)
from ui.components import StatusBadge, NeonCard, get_status_info


class AnimalDetailWindow(Toplevel):

    def __init__(self, parent, animal_id):
        super().__init__(parent)
        self.db = ZooSmartDB()
        self.animal_id = animal_id

        self.title(f"Fiche animal #{animal_id:04}")
        self.geometry("1200x900")
        self.configure(bg=BG_DEEP)
        self.transient(parent)
        self.focus_set()

        self._load_data()
        if not self.data:
            self.destroy()
            return

        self._build_interface()
        self._fill_bio()

    def _load_data(self):
        try:
            with self.db._get_connection() as conn:
                conn.row_factory = None
                res = conn.execute("SELECT * FROM Animaux WHERE id = ?", (self.animal_id,)).fetchone()
                if res:
                    cols = [d[0] for d in conn.execute("SELECT * FROM Animaux LIMIT 1").description]
                    self.data = dict(zip(cols, res))
                else:
                    self.data = None
        except Exception as e:
            print(f"[detail] erreur chargement: {e}")
            self.data = None

    def _build_interface(self):
        # header en haut
        hdr = tk.Frame(self, bg=BG_PANEL, height=100)
        hdr.pack(side=tk.TOP, fill=tk.X)
        hdr.pack_propagate(False)

        titles = tk.Frame(hdr, bg=BG_PANEL, padx=30, pady=20)
        titles.pack(side=tk.LEFT)
        tk.Label(titles, text=f"Fiche santé — {self.data['nom'].upper()}", bg=BG_PANEL, fg=ACCENT, font=("Consolas", 22, "bold")).pack(anchor="w")
        tk.Label(titles, text=f"Espèce : {self.data['espece']}   Puce : {self.data['id_puce']}", bg=BG_PANEL, fg=TEXT_SECONDARY, font=("Consolas", 10)).pack(anchor="w")

        self.status_container = tk.Frame(hdr, bg=BG_PANEL)
        self.status_container.pack(side=tk.RIGHT, padx=30)
        StatusBadge(self.status_container, status=self.data['statut_sante']).pack()

        tk.Frame(self, bg=ACCENT, height=2).pack(fill=tk.X)

        mid = tk.Frame(self, bg=BG_DEEP)
        mid.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        mid.columnconfigure(0, weight=1)
        mid.columnconfigure(1, weight=1)

        # gauche
        left = tk.Frame(mid, bg=BG_DEEP)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        sensor_color = HEALTH_SAIN if "OK" in str(self.data.get('statut_capteurs')) else HEALTH_CRITICAL
        self.sensor_card = NeonCard(left, title="Capteurs IoT", icon="📡", accent_color=sensor_color)
        self.sensor_card.pack(fill=tk.X, pady=10)
        tk.Label(self.sensor_card.content, text="Signal : 📶 stable  |  Batterie : 🔋 98%",
                 bg=BG_CARD, fg=TEXT_DIM, font=("Consolas", 8)).pack(anchor="w")
        tk.Label(self.sensor_card.content,
                 text=str(self.data.get('statut_capteurs', 'inactifs')).upper(),
                 bg=BG_CARD, fg=sensor_color, font=("Consolas", 14, "bold")).pack(pady=10)

        self.bio_card = NeonCard(left, title="Données biométriques", icon="🧬")
        self.bio_card.pack(fill=tk.BOTH, expand=True)

        # droite
        right = tk.Frame(mid, bg=BG_DEEP)
        right.grid(row=0, column=1, sticky="nsew", padx=(10, 0))

        diag_color = HEALTH_CRITICAL if self.data.get('maladie_actuelle') else HEALTH_SAIN
        self.diag_card = NeonCard(right, title="Diagnostic", icon="🔬", accent_color=diag_color)
        self.diag_card.pack(fill=tk.X, pady=10)
        tk.Label(self.diag_card.content,
                 text=str(self.data.get('maladie_actuelle', 'Aucune pathologie détectée')).upper(),
                 bg=BG_CARD, fg=diag_color, font=("Consolas", 14, "bold")).pack(pady=10)

        self.reco_card = NeonCard(right, title="Protocole de soins", icon="🛡️", accent_color=BLUE_LIGHT)
        self.reco_card.pack(fill=tk.X, pady=10)
        reco = self.data.get('recommandation_soin', 'Observer le comportement habituel. Analyse périodique recommandée.')
        tk.Label(self.reco_card.content, text=reco, bg=BG_CARD, fg=TEXT_PRIMARY,
                 font=("Consolas", 10), wraplength=500, justify="left").pack(pady=10, fill=tk.X)

        # lien tutoriel si dispo
        self.tuto_card = NeonCard(right, title="Ressources", icon="📚")
        self.tuto_card.pack(fill=tk.BOTH, expand=True)
        url = self.data.get('tutoriel_url')
        if url:
            btn = tk.Button(self.tuto_card.content, text="▶ Ouvrir le tutoriel", bg=ACCENT_DARK, fg=TEXT_WHITE,
                            font=("Consolas", 10, "bold"), relief="flat", padx=20, pady=10, cursor="hand2",
                            command=lambda: webbrowser.open(url))
            btn.pack(pady=20)
            tk.Label(self.tuto_card.content, text=f"Source : {url}", bg=BG_CARD, fg=TEXT_DIM, font=("Consolas", 7)).pack()
        else:
            tk.Label(self.tuto_card.content, text="Aucune ressource disponible", bg=BG_CARD, fg=TEXT_DIM, font=("Consolas", 9)).pack(pady=20)

    def _fill_bio(self):
        grid = tk.Frame(self.bio_card.content, bg=BG_CARD)
        grid.pack(fill=tk.X)

        # les infos à afficher dans le panneau bio
        info = [
            ("Espèce", self.data['espece']),
            ("Sous-espèce", self.data.get('sous_espece', '-')),
            ("Âge", f"{self.data['age']} ans"),
            ("Poids", f"{self.data['poids_kg']} kg"),
            ("Section", self.data['section']),
            ("Enclos", self.data['enclos']),
        ]

        for label, val in info:
            row = tk.Frame(grid, bg=BG_CARD_ALT)
            row.pack(fill=tk.X, pady=1)
            tk.Label(row, text=label, bg=BG_CARD_ALT, fg=TEXT_DIM, font=("Consolas", 8, "bold"), width=15, anchor="w").pack(side=tk.LEFT, padx=5, pady=5)
            tk.Label(row, text=str(val), bg=BG_CARD_ALT, fg=TEXT_PRIMARY, font=("Consolas", 9)).pack(side=tk.LEFT)


class AnimalDetailFrame(ttk.Frame):
    def __init__(self, parent=None, on_back=None, **kw):
        super().__init__(parent, **kw)

    def load_animal(self, animal_id):
        AnimalDetailWindow(self.winfo_toplevel(), animal_id)
