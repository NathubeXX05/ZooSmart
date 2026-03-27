"""
world_view.py  –  ZooSmart 3D EXPERIENCE : EDITION PRESTIGE
=============================================================
Refactorisé pour une esthétique supérieure et un éclairage dynamique.
"""

import sys
import os
from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
from ursina.shaders import lit_with_shadows_shader

# ── Configuration du Path ───────────────────────────────────────────────────
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(SCRIPT_DIR)
ROOT_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, '..'))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

try:
    from db.db import ZooSmartDB
except ImportError:
    sys.path.append('..')
    from db.db import ZooSmartDB

# ── Configuration Visuelle ───────────────────────────────────────────────────

MODEL_MAPPING = {
    'Lion':    {'model': 'Lion.obj',    'texture': 'Lion_BaseColor.png',   'scale': 0.12},
    'Gorille': {'model': 'Mesh_Gorilla.obj', 'texture': 'Tex_Gorilla.png', 'scale': 0.06},
    'Éléphant':{'model': 'Elephant.obj', 'texture': 'Elephant_BaseColor.png', 'scale': 0.18},
    'Girafe':  {'model': 'Giraffe.obj', 'texture': 'Giraffe_BaseColor.png', 'scale': 0.1},
    'Dauphin': {'model': 'Dolphin.obj',  'texture': 'Dolphin_BaseColor.png', 'scale': 0.08},
    'Tigre':   {'model': 'Mesh_BengalTiger.obj', 'texture': 'Tex_BengalTiger.png', 'scale': 0.1},
    'Flamant': {'model': 'Flamingo.obj', 'scale': 1.0}
}

class Animal3D(Button):
    def __init__(self, data, position=(0,0,0)):
        species = data['species']
        m_info = MODEL_MAPPING.get(species, {'model': 'cube', 'scale': 2.0, 'color': color.green})
        
        ent_model = m_info.get('model', 'cube')
        ent_tex   = m_info.get('texture')
        ent_scale = m_info.get('scale', 1.0)
        ent_color = m_info.get('color', color.white)
        
        super().__init__(
            parent=scene,
            model=ent_model,
            texture=ent_tex,
            color=ent_color,
            scale=ent_scale,
            position=position,
            collider='mesh', # Plus précis pour le raycasting
            shader=lit_with_shadows_shader, # Rendu pro avec ombres
            data=data
        )
        self.tooltip = Tooltip(f"{data['name']} ({data['species']})", background_color=color.black66)
        
        # Halo de sélection (invisible au début)
        self.highlight = Entity(parent=self, model='sphere', color=color.cyan, scale=1.1, alpha=0, shader=lit_with_shadows_shader)

        if data['status'] in ('MALADE', 'CRITIQUE'):
            # Particules de larmes (optimisées)
            self.particle_timer = 0
            
    def update(self):
        if hasattr(self, 'particle_timer'):
            self.particle_timer += time.dt
            if self.particle_timer > 0.4:
                drop = Entity(model='sphere', color=color.cyan, scale=0.1, position=self.position + (0, 4, 0))
                drop.animate_position(drop.position - (0, 4, 0), duration=1.5, curve=curve.linear)
                drop.animate_scale(0, duration=1.5)
                destroy(drop, delay=1.6)
                self.particle_timer = 0
        
    def on_mouse_enter(self):
        self.highlight.alpha = 0.3
        
    def on_mouse_exit(self):
        self.highlight.alpha = 0
        
    def on_click(self):
        i = self.data
        msg = f"--- RAPPORT MEDICAL ---\nNOM: {i['name']}\nMALADIE: {i.get('maladie_actuelle','NEANT')}\nCAPTEURS: {i.get('statut_capteurs','OK')}\nRECO: {i.get('recommandation_soin','-')}"
        info_panel.text = msg
        info_panel.enabled = True
        info_panel.animate_color(color.azure, duration=0.2)
        info_panel.animate_color(color.white, duration=0.2, delay=0.2)

# ── Main Engine ─────────────────────────────────────────────────────────────

def start_3d_world():
    app = Ursina(title="ZooSmart 3D - PRESTIGE EDITION", borderless=False)
    
    # ── Éclairage Premium ──
    AmbientLight(color=color.rgba(100, 100, 100, 255)) # Lumière d'ambiance plus vive
    sun = DirectionalLight(shadows=True, color=color.white)
    sun.look_at(Vec3(1, -1, 1))

    # Ciel et Environnement
    Sky(texture='sky_default') # Un ciel plus réaliste
    ground = Entity(model='plane', collider='box', scale=500, texture='grass', color=color.green, texture_scale=(100,100), shader=lit_with_shadows_shader)
    
    # Éléments décoratifs (Arbres et Rochers)
    for _ in range(25):
        pos = (random.uniform(-100,100), 20, random.uniform(-100,100))
        Entity(model='sphere', color=color.white, scale=(15, 5, 20), position=pos, alpha=0.8)

    for _ in range(60):
        t_pos = (random.uniform(-150,150), 0, random.uniform(-150,150))
        tree = Entity(model='cube', color=color.brown, scale=(1.2, 7, 1.2), position=t_pos, collider='box', shader=lit_with_shadows_shader)
        Entity(parent=tree, model='sphere', color=color.green, scale=(4, 4, 4), y=0.7, shader=lit_with_shadows_shader)

    # ── Contrôles Joueur ──
    player = FirstPersonController(y=2, speed=10)
    player.cursor.color = color.cyan
    
    # ── Interface UI Pro ──
    global info_panel
    info_panel = Text(text="C'est le monde 3D augmenté pour les soignants.", position=(-0.85, 0.4), background=True, scale=1.5, color=color.white)
    
    # ── Chargement des Données ──
    db = ZooSmartDB()
    try:
        rows = db._get_connection().execute("SELECT * FROM Animaux").fetchall()
        for row in rows:
            d = dict(row)
            data = {**d, 'name': d['nom'], 'species': d['espece'], 'status': d['statut_sante']}
            px = d.get('pos_x', random.uniform(-50, 50))
            pz = d.get('pos_z', random.uniform(-50, 50))
            Animal3D(data, position=(px, 0.5, pz))
    except Exception as e:
        print(f"Erreur lors du chargement des données: {e}")
        # En cas d'erreur SQLite, on tente de reconnecter avec un chemin absolu direct
        import sqlite3
        abs_db = os.path.abspath(os.path.join(ROOT_DIR, 'db', 'zoosmart.db'))
        print(f"Tentative de secours avec: {abs_db}")
        rows = sqlite3.connect(abs_db).execute("SELECT * FROM Animaux").fetchall()
        # ... logic to refetch ...

    app.run()

if __name__ == "__main__":
    start_3d_world()
