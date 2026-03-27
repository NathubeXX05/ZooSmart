import subprocess
import os
import sys
import tkinter as tk
from tkinter import END, VERTICAL
from tkinter.ttk import Frame, Treeview, Scrollbar

from db.db import ZooSmartDB
from ui.theme import (
    BG_DEEP, BG_PANEL, BG_CARD,
    ACCENT, ACCENT_DARK, TEXT_PRIMARY, TEXT_SECONDARY, TEXT_WHITE,
    HEALTH_SAIN, HEALTH_SICK, HEALTH_CRITICAL,
    FONT_HEADER, BLUE_PRIMARY
)
from ui.components import StatBlock, apply_global_styles
from ui.animal_detail_frame import AnimalDetailWindow


class DashboardFrame(Frame):

    def __init__(self, parent=None, on_animal_selected=None, **kw):
        super().__init__(parent, **kw)
        apply_global_styles()
        self.configure(style="Zoo.TFrame")

        self.db = ZooSmartDB()
        self._on_animal_selected = on_animal_selected

        self.canvas = tk.Canvas(self, bg=BG_DEEP, highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self._build_layout()
        self._refresh_data()

    def _build_layout(self):
        hdr = tk.Frame(self.canvas, bg=BG_PANEL, height=130)
        hdr.place(x=0, y=0, relwidth=1)

        titles = tk.Frame(hdr, bg=BG_PANEL, padx=50, pady=25)
        titles.pack(side=tk.LEFT)
        tk.Label(titles, text="🐾 ZooSmart — Tableau de bord", bg=BG_PANEL, fg=ACCENT, font=FONT_HEADER).pack(anchor="w")
        tk.Label(titles, text="Gestion sanitaire animale", bg=BG_PANEL, fg=TEXT_SECONDARY, font=("Consolas", 9)).pack(anchor="w")

        btns = tk.Frame(hdr, bg=BG_PANEL, padx=50)
        btns.pack(side=tk.RIGHT)

        self.ludic_btn = tk.Button(
            btns, text="🌍 Vue 3D", bg=BLUE_PRIMARY, fg=TEXT_WHITE,
            font=("Consolas", 10, "bold"), relief="flat", padx=20, pady=10,
            activebackground=ACCENT, cursor="hand2", command=self._launch_3d_mode
        )
        self.ludic_btn.pack(side=tk.RIGHT, padx=10)

        tk.Label(btns, text="● Interface pro active", bg=BG_PANEL, fg=ACCENT, font=("Consolas", 8, "bold")).pack(side=tk.RIGHT, padx=20)

        # zone stats en haut
        self.stat_container = tk.Frame(self.canvas, bg=BG_DEEP)
        self.stat_container.place(x=50, y=150, relwidth=0.92, height=140)

        # tableau principal
        table_f = tk.Frame(self.canvas, bg=BG_PANEL, highlightthickness=1, highlightbackground=ACCENT_DARK)
        table_f.place(x=50, y=320, relwidth=0.92, relheight=0.55)

        cols = ("id", "name", "species", "section", "status")
        self.animal_tree = Treeview(table_f, columns=cols, show="headings", style="Zoo.Treeview")

        # en-têtes du tableau
        headers = {
            "id": "ID",
            "name": "Nom",
            "species": "Espèce",
            "section": "Section",
            "status": "Santé"
        }
        for c, h in headers.items():
            self.animal_tree.heading(c, text=h)
            self.animal_tree.column(c, anchor="center")

        self.animal_tree.column("name", width=400, anchor="w")

        sb = Scrollbar(table_f, orient=VERTICAL, command=self.animal_tree.yview, style="Zoo.Vertical.TScrollbar")
        self.animal_tree.configure(yscrollcommand=sb.set)
        self.animal_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        sb.pack(side=tk.RIGHT, fill=tk.Y)

        self.animal_tree.bind("<Double-1>", self._on_row_double_click)

    def _launch_3d_mode(self):
        script = os.path.join(os.path.dirname(os.path.dirname(__file__)), "serve_3d.py")
        subprocess.Popen([sys.executable, script])
        print("vue 3D lancée")

    def _refresh_data(self):
        stats = self.db.get_dashboard_stats()

        for w in self.stat_container.winfo_children():
            w.destroy()

        # couleurs des blocs stats
        colors = [HEALTH_SAIN, ACCENT, "#FFA000", "#1565C0", HEALTH_SICK, HEALTH_CRITICAL, "#AA00FF"]
        data = [
            ("Sains",    stats["healthy"],              colors[0]),
            ("Suivis",   14,                            colors[1]),
            ("Capteurs", "100%",                        colors[2]),
            ("Analyses", stats["total"] * 2,            colors[3]),
            ("Malades",  stats.get("sick", 0),          colors[4]),
            ("Alertes",  stats.get("alerts_total", 0),  colors[5]),
            ("Total",    stats["total"],                colors[6]),
        ]
        for label, val, color in data:
            StatBlock(self.stat_container, label, str(val), color).pack(side=tk.LEFT, padx=8, expand=True)

        # rempli le tableau
        self.animal_tree.delete(*self.animal_tree.get_children())
        for a in self.db.get_animals():
            self.animal_tree.insert("", END, iid=str(a["id"]),
                                    values=(f"AN-{a['id']:04}", a["name"].upper(), a["species"], a["section"], a["status"]))

    def _on_row_double_click(self, _):
        sel = self.animal_tree.focus()
        if sel:
            AnimalDetailWindow(self.winfo_toplevel(), int(sel))
