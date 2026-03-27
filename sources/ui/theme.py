"""
theme.py  –  Système de design ZooSmart
=========================================
Centralise toutes les couleurs, polices et styles graphiques.
"""

# Palette principale (Néon Dark / Figma)
BG_DEEP      = "#05101C"     # Fond principal plus profond
BG_PANEL     = "#0A1A2E"     # Panneaux et en-têtes
BG_CARD      = "#0D2040"     # Cartes de premier niveau
BG_CARD_ALT  = "#091830"     # Cartes secondaires / alternées

# Couleurs d'accentuation
ACCENT       = "#00BFA5"     # Teal brillant
ACCENT_DARK  = "#00897B"     # Teal sombre
BLUE_PRIMARY = "#1565C0"     # Bleu médical
BLUE_LIGHT   = "#42A5F5"     # Bleu information

# Sémantique Santé
HEALTH_SAIN      = "#00E676"  # Vert
HEALTH_SICK      = "#FFD600"  # Jaune
HEALTH_CRITICAL  = "#FF1744"  # Rouge
HEALTH_RECOVER   = "#FF6D00"  # Orange
HEALTH_QUAR      = "#AA00FF"  # Violet
HEALTH_DECEASED  = "#546E7A"  # Gris

# Typographie et Couleurs de Texte
TEXT_PRIMARY   = "#E0F2F1"    # Presque blanc
TEXT_SECONDARY = "#80CBC4"    # Teal pastel
TEXT_DIM       = "#546E7A"    # Gris discret
TEXT_WHITE     = "#FFFFFF"

# Polices
FONT_MAIN   = ("Consolas", 10)
FONT_BOLD   = ("Consolas", 10, "bold")
FONT_TITLE  = ("Consolas", 18, "bold")
FONT_HEADER = ("Consolas", 24, "bold")

# Mappings
STATUS_MAP = {
    "SAIN":         {"color": HEALTH_SAIN,     "icon": "✔"},
    "MALADE":       {"color": HEALTH_SICK,     "icon": "⚕"},
    "CRITIQUE":     {"color": HEALTH_CRITICAL, "icon": "⚠"},
    "CONVALESCENT": {"color": HEALTH_RECOVER,  "icon": "↻"},
    "QUARANTAINE":  {"color": HEALTH_QUAR,     "icon": "⬡"},
    "DÉCÉDÉ":       {"color": HEALTH_DECEASED, "icon": "✕"}
}

ALERT_MAP = {
    "INFO":      {"color": BLUE_LIGHT,   "icon": "ℹ"},
    "ATTENTION": {"color": HEALTH_SICK,  "icon": "⚠"},
    "CRITIQUE":  {"color": HEALTH_CRITICAL, "icon": "🚨"}
}
