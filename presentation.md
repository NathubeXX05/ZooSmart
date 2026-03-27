# Présentation du projet — ZooSmart

## Présentation globale

**Naissance de l'idée**

L'idée est née d'un constat simple : dans beaucoup de parcs zoologiques, le suivi médical des animaux se fait encore sur papier ou via des tableurs peu pratiques. Nous avons voulu développer un outil numérique moderne, centralisé et facile à utiliser pour les soigneurs animaliers.

**Problématique initiale**

Comment permettre aux soigneurs d'un zoo de suivre efficacement l'état de santé de chaque animal, de visualiser les alertes critiques, et d'accéder rapidement aux historiques médicaux, sans avoir besoin d'une connexion internet ni d'un serveur coûteux ?

**Objectifs de la solution**

- Offrir un tableau de bord clair affichant les statuts de santé en temps réel
- Permettre la consultation de fiches détaillées par animal (constantes vitales, historique médical, alertes)
- Proposer une visualisation 3D des enclos pour rendre l'outil attractif et intuitif
- Fonctionner entièrement en local, sans dépendance externe

---

## Présentation de l'équipe

Notre équipe est composée de quatre membres, chacun ayant pris en charge un aspect technique distinct :

| Membre | Rôle technique |
|---|---|
| **Bryan Louis** | Développement de l'application Python (Tkinter), refactorisation de l'architecture, intégration des composants, débogage |
| **Elifsu Kara** | Conception et implémentation de la base de données SQLite (schéma, tables, requêtes) |
| **Dilan Shanmugeswarathas** | Intégration des modèles 3D (format `.obj`) et développement de la scène Three.js |
| **Meriam Maraghni** | Documentation technique, présentation du projet, rédaction des fichiers README et presentation |

**Répartition des tâches**

- Conception de l'architecture globale : équipe complète (brainstorming initial)
- Base de données SQLite : Elifsu
- Interface graphique Tkinter : Bryan
- Vue 3D (Three.js / HTML) : Dilan
- Documentation et présentation : Meriam + relecture équipe

**Temps estimé**

Environ 3 à 4 semaines de développement, à raison de plusieurs séances hebdomadaires.

---

## Étapes du projet

1. **Idéation** — Choix du thème (zoo / suivi sanitaire), définition des fonctionnalités cibles
2. **Base de départ** — Récupération et analyse du projet open source PyPokedex comme point de départ structurel
3. **Refactorisation** — Transformation complète de l'architecture pour le domaine vétérinaire (renommage, nouvelles tables, nouveau design)
4. **Développement de la BDD** — Création du schéma SQL avec les tables `Animaux`, `Alertes`, `Historique_Medical`, `Signes_Vitaux`
5. **Interface graphique** — Développement du tableau de bord, des fiches animaux et du système de filtres
6. **Vue 3D** — Intégration des modèles 3D d'animaux dans une scène Three.js avec terrain et navigation
7. **Tests et débogage** — Vérification du bon fonctionnement des requêtes SQL, de l'affichage et de la navigation

---

## Validation de l'opérationnalité et du fonctionnement

**État d'avancement au moment du dépôt**

L'application est fonctionnelle dans son ensemble : tableau de bord opérationnel, fiches animaux accessibles, base de données alimentée avec des données de test réalistes, vue 3D navigable.

**Vérification du bon fonctionnement**

- Tests manuels des principales fonctionnalités (filtres, double-clic sur un animal, ouverture de la vue 3D)
- Vérification des requêtes SQL directement via le module `db.py` et le script `verification.py`
- Tests de lancement sur des machines différentes pour s'assurer de la portabilité

**Difficultés rencontrées**

- *Compatibilité des modèles 3D* : certains fichiers `.obj` nécessitaient un ajustement de l'échelle et de l'orientation
- *Liaison BDD ↔ UI* : adapter les noms de colonnes SQL (en français) aux clés attendues par l'interface (en anglais) a nécessité une couche de mapping dans `db.py`
- *Performance Tkinter* : l'affichage du tableau avec beaucoup d'animaux a requis une optimisation des requêtes SQL

---

## Ouverture

**Idées d'amélioration**

- Ajout d'un système de notifications automatiques pour les alertes critiques
- Export PDF des fiches animaux
- Authentification par profil (soigneur, vétérinaire, directeur)
- Version web ou mobile pour un accès à distance

**Analyse critique**

Le projet nous a permis de confronter nos compétences théoriques à un cas d'usage concret. Nous avons appris à travailler en équipe sur un même dépôt, à gérer les conflits techniques entre nos composants, et à prendre des décisions d'architecture.

**Compétences développées**

- Python avancé (Tkinter, SQLite3, modules)
- SQL (conception de schéma, requêtes avec filtres, jointures)
- HTML/JavaScript/Three.js (rendu 3D dans le navigateur)
- Git et travail collaboratif

**Démarche d'inclusion**

L'interface a été pensée pour être lisible avec des couleurs contrastées et des icônes accompagnant chaque statut de santé, afin d'améliorer l'accessibilité pour les utilisateurs ayant des difficultés de lecture.

**Note sur l'utilisation de l'IA**

Des outils d'IA (Claude, Gemini) ont été utilisés comme assistants de développement pour accélérer certaines phases (génération initiale de la structure BDD, aide à la refactorisation). Tous les choix techniques, la conception, l'intégration et le débogage ont été réalisés par les membres de l'équipe.
