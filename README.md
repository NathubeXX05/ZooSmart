# ZooSmart — Système de suivi sanitaire animalier

Application bureau Python permettant aux soigneurs animaliers de suivre en temps réel l'état de santé des animaux d'un parc zoologique.

## Pour commencer

Ces instructions permettent de lancer ZooSmart sur votre machine locale.

### Pré-requis

- **Python 3.10 ou supérieur** — [python.org](https://www.python.org/downloads/)
- **Tkinter** — inclus par défaut avec Python sur Windows
- **SQLite3** — inclus dans la bibliothèque standard Python
- **Navigateur web** — pour la vue 3D (Chrome, Firefox, Edge)

Aucune bibliothèque tierce n'est requise.

### Installation

1. Télécharger ou cloner le dépôt

2. Initialiser la base de données (crée les tables et insère les données de démonstration) :

```bash
python init_db.py
```

3. *(Optionnel)* Ajouter des données supplémentaires :

```bash
python insert_data.py
```

## Démarrage

Lancer l'application :

```bash
python sources/main.py
```

Pour accéder à la vue 3D des enclos, cliquer sur le bouton `🌍 Vue 3D` dans le tableau de bord.

## Fabriqué avec

- [Python 3.12](https://www.python.org/) — langage principal
- [Tkinter](https://docs.python.org/3/library/tkinter.html) — interface graphique bureau
- [SQLite3](https://www.sqlite.org/) — base de données locale embarquée
- [Three.js](https://threejs.org/) — rendu 3D dans le navigateur
- Modèles 3D animaux (`.obj`) — assets libres de droits
- [PyPokedex](https://github.com/mshoaibdev/PyPokedex) — projet open source utilisé comme base structurelle, entièrement refactorisé

**Outils d'assistance**
- Claude / Gemini — utilisés comme assistants de développement (structure BDD, aide à la refactorisation). La conception, l'intégration et le débogage ont été réalisés par l'équipe.

## Versions

- **v2.0.1** — Version finale concours : tableau de bord, fiches animaux, vue 3D, système d'alertes
- **v1.0.0** — Prototype initial (base PyPokedex adaptée)

## Auteurs

- **Bryan Louis** — Application Python, interface Tkinter, intégration vue 3D
- **Elifsu Kara** — Conception et implémentation de la base de données SQLite
- **Dilan Shanmugeswarathas** — Intégration des modèles 3D et scène Three.js
- **Meriam Maraghni** — Présentation du projet et documentation

Projet réalisé dans le cadre des **Trophées NSI 2026**.

## License

Ce projet est sous licence GPL v3 — voir le fichier [LICENSE](LICENSE) pour plus d'informations.