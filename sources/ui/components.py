import tkinter as tk
from tkinter.ttk import Style, Frame, Scrollbar
import math

from ui.theme import (
    BG_DEEP, BG_PANEL, BG_CARD, BG_CARD_ALT,
    ACCENT, ACCENT_DARK, TEXT_PRIMARY, TEXT_SECONDARY, TEXT_DIM, TEXT_WHITE,
    STATUS_MAP, ALERT_MAP, BLUE_LIGHT, HEALTH_CRITICAL, HEALTH_SAIN
)


def get_status_info(status):
    return STATUS_MAP.get(status, {"color": BLUE_LIGHT, "icon": "?"})


class CustomFrame(tk.Frame):
    def __init__(self, parent, **kw):
        super().__init__(parent, bg=BG_DEEP, **kw)


class NeonCard(tk.Frame):
    # carte avec bordure colorée et header
    def __init__(self, parent, title="", icon="◈", accent_color=ACCENT_DARK, **kw):
        super().__init__(parent, bg=BG_CARD, highlightthickness=1, highlightbackground=accent_color, **kw)

        if title:
            hdr = tk.Frame(self, bg=accent_color, padx=10, pady=6)
            hdr.pack(fill=tk.X)
            tk.Label(hdr, text=f"{icon}  {title}", bg=accent_color, fg=TEXT_WHITE,
                     font=("Consolas", 9, "bold")).pack(side=tk.LEFT)

        self.content = tk.Frame(self, bg=BG_CARD, padx=10, pady=8)
        self.content.pack(fill=tk.BOTH, expand=True)


class StatBlock(tk.Frame):
    def __init__(self, parent, label, value, color, **kw):
        super().__init__(parent, bg=BG_CARD, highlightthickness=1, highlightbackground=color, width=210, height=120, **kw)
        self.pack_propagate(False)
        tk.Label(self, text=value, bg=BG_CARD, fg=color, font=("Consolas", 24, "bold")).pack(expand=True, pady=10)
        tk.Label(self, text=label.upper(), bg=BG_CARD, fg=TEXT_SECONDARY, font=("Consolas", 8, "bold")).pack(expand=True, pady=10)


class StatusBadge(tk.Frame):
    def __init__(self, parent, status="SAIN", **kw):
        info = get_status_info(status)
        super().__init__(parent, bg=info["color"], padx=8, pady=3, **kw)
        tk.Label(self, text=f"{info['icon']}  {status}", bg=info["color"], fg=BG_DEEP,
                 font=("Consolas", 8, "bold")).pack()


class ThreeDViewer(tk.Canvas):
    # petit cube 3D animé, juste pour l'esthétique
    def __init__(self, parent, **kw):
        super().__init__(parent, bg="#02080F", highlightthickness=1, highlightbackground=ACCENT_DARK, **kw)
        self._angle = 0
        self._pts = [
            (-30,-30,-30), (30,-30,-30), (30,30,-30), (-30,30,-30),
            (-30,-30,30),  (30,-30,30),  (30,30,30),  (-30,30,30)
        ]
        self._animate()

    def _animate(self):
        self.delete("all")
        self._angle += 0.05
        cx, cy = self.winfo_width() / 2, self.winfo_height() / 2
        proj = []
        for x, y, z in self._pts:
            rx = x * math.cos(self._angle) - z * math.sin(self._angle)
            rz = x * math.sin(self._angle) + z * math.cos(self._angle)
            f = 200 / (rz + 100)
            proj.append((cx + rx*f, cy + y*f))

        edges = [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]
        for a, b in edges:
            self.create_line(proj[a], proj[b], fill=ACCENT, width=1)

        self.create_text(10, 10, text="3D: ONLINE", fill=ACCENT, font=("Consolas", 7), anchor="nw")
        self.after(20, self._animate)


class CustomScrollbar(Scrollbar):
    pass


def apply_global_styles():
    s = Style()
    s.theme_use("clam")
    s.configure("Zoo.TFrame", background=BG_DEEP)
    s.configure("Zoo.TNotebook", background=BG_DEEP, borderwidth=0)
    s.configure("Zoo.TNotebook.Tab", background=BG_PANEL, foreground=TEXT_SECONDARY,
                font=("Consolas", 10, "bold"), padding=(16, 7))
    s.map("Zoo.TNotebook.Tab",
          background=[("selected", ACCENT_DARK)],
          foreground=[("selected", TEXT_WHITE)])
    s.configure("Zoo.Treeview", background=BG_PANEL, fieldbackground=BG_PANEL,
                foreground=TEXT_PRIMARY, font=("Consolas", 10), rowheight=32)
    s.configure("Zoo.Treeview.Heading", background=BG_CARD, foreground=ACCENT,
                font=("Consolas", 9, "bold"), relief="flat")
    s.configure("Zoo.Vertical.TScrollbar", background=BG_PANEL, troughcolor=BG_DEEP,
                borderwidth=0, arrowsize=12)
