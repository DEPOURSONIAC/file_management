# FileForge

### Universal File Processing & Intelligence Platform

**FileForge** est une plateforme locale et extensible de traitement, d'analyse et de transformation de fichiers. Son objectif est de pouvoir travailler avec une grande variété de formats, qu'ils soient connus, inconnus, lisibles ou binaires.

Le projet combine **Python, Rust et C**, chacun ayant un rôle précis dans l'architecture.

L'ambition est de construire un outil puissant, modulaire et professionnel, capable de télécharger, analyser, convertir, extraire, optimiser et inspecter des fichiers depuis une seule application.

---

## Sommaire

- [Vision du projet](#-vision-du-projet)
- [Fonctionnalités principales](#-fonctionnalités-principales)
- [Architecture technique](#-architecture-technique)
- [Répartition des langages](#-répartition-des-langages)
- [Structure du projet](#-structure-du-projet)
- [Fonctionnement général](#-fonctionnement-général)
- [Sécurité](#-sécurité)
- [Tests et qualité](#-tests-et-qualité)
- [Roadmap](#-roadmap)
- [Objectifs à long terme](#-objectifs-à-long-terme)
- [Principes de développement](#-principes-de-développement)

---

## 🚀 Vision du projet

FileForge ne doit pas être un simple convertisseur de fichiers.

Il doit devenir une **boîte à outils universelle pour comprendre et manipuler les fichiers**.

L'application devra notamment être capable de :

- Télécharger des vidéos et des fichiers audio depuis des URL compatibles.
- Convertir des fichiers entre différents formats.
- Détecter automatiquement le véritable type d'un fichier.
- Analyser des fichiers binaires inconnus.
- Lire les métadonnées et les structures internes.
- Extraire des données de fichiers compressés.
- Décoder des contenus encodés.
- Inspecter des exécutables et des fichiers compilés.
- Désassembler et décompiler certains programmes lorsque cela est techniquement possible.
- Optimiser et compresser des fichiers.
- Automatiser des opérations complexes sur plusieurs fichiers.

Le tout dans une application cohérente, principalement locale, avec une architecture pensée pour évoluer.

## 🧩 Fonctionnalités principales

### 1. Media Downloader

Un moteur de téléchargement permettant de récupérer des contenus depuis des URL compatibles.

Fonctionnalités envisagées :

- Téléchargement audio et vidéo.
- Sélection de la qualité.
- Sélection du format de sortie.
- Extraction audio depuis une vidéo.
- Récupération des métadonnées disponibles.
- Choix du dossier de destination.
- Affichage de la progression.
- Gestion des erreurs et des interruptions.
- Conversion automatique après téléchargement.

Technologies envisagées :
- `yt-dlp`
- `FFmpeg`
- `FFprobe`

Les téléchargements devront respecter les droits d'auteur, les conditions d'utilisation des plateformes et les contrôles d'accès. FileForge ne cherchera pas à contourner les DRM ou les protections d'accès.

### 2. Universal Converter

Un moteur de conversion capable de traiter plusieurs catégories de fichiers.

| Catégorie | Formats envisagés |
|---|---|
| Images | PNG, JPG, WEBP, BMP, GIF, SVG |
| Documents | PDF, DOCX, TXT, ODT |
| Tableurs | CSV, XLSX, ODS |
| Données | JSON, YAML, XML, CSV |
| Audio | MP3, WAV, FLAC, OGG, M4A |
| Vidéo | MP4, MKV, WEBM, MOV, AVI |
| Archives | ZIP, TAR, TAR.GZ, 7Z, RAR |
| 3D | Formats à définir |

Fonctionnalités :
- Détection automatique du format.
- Choix du format de destination.
- Sélection automatique d'un convertisseur adapté.
- Conversion simple ou par lots.
- Compression pendant la conversion lorsque possible.
- Gestion des métadonnées.
- Vérification du résultat.

### 3. Universal Inspector

L'un des composants les plus importants et différenciants de FileForge.

Son rôle : permettre d'examiner un fichier même lorsque son extension est inconnue ou que son contenu n'est pas directement lisible.

Fonctionnalités envisagées :

- Identification du type réel du fichier.
- Analyse des signatures binaires (magic bytes).
- Lecture des en-têtes.
- Affichage hexadécimal.
- Extraction de chaînes de caractères.
- Analyse des métadonnées.
- Détection de données compressées.
- Inspection de structures internes.
- Comparaison de fichiers.
- Calcul de hash (SHA-256, SHA-512, etc.).
- Détection de fichiers malformés ou incomplets.
- Identification des opérations possibles sur le fichier.

L'objectif est de fournir une réponse à cette question :

**« Qu'est-ce que ce fichier, comment est-il construit et que puis-je faire avec ? »**

### 4. Binary Analysis & Reverse Engineering

Un moteur consacré à l'analyse de fichiers binaires et de programmes compilés.

Fonctionnalités envisagées :

- Identification des exécutables.
- Analyse des fichiers ELF sous Linux.
- Inspection des sections et des en-têtes.
- Extraction des symboles lorsqu'ils sont disponibles.
- Extraction des chaînes de caractères.
- Désassemblage.
- Décompilation lorsque le format et les outils le permettent.
- Analyse des dépendances.
- Inspection des bibliothèques et fichiers natifs.

Technologies envisagées :
- Capstone
- Ghidra
- LLVM

**Important :** la décompilation ne permet généralement pas de retrouver exactement le code source original. Elle produit une représentation reconstruite du programme, dont la précision dépend du binaire et des informations disponibles.

### 5. Compression & Optimization Engine

Un moteur consacré à la réduction de taille et à l'optimisation.

Fonctionnalités :
- Compression et décompression.
- Optimisation d'images.
- Optimisation audio et vidéo.
- Réduction de la taille des documents.
- Détection de doublons.
- Comparaison avant/après.
- Profils d'optimisation.
- Traitement de plusieurs fichiers.

### 6. Processing & Automation Engine

Un moteur permettant de combiner plusieurs opérations dans un même traitement.

Exemple de workflow :

`Télécharger → Analyser → Extraire → Convertir → Compresser → Vérifier`

Fonctionnalités :
- Traitement par lots.
- File d'attente des tâches.
- Exécution parallèle.
- Progression individuelle.
- Annulation des opérations.
- Gestion des erreurs.
- Historique des traitements.
- Workflows personnalisables.

---

## 🏗️ Architecture technique

FileForge repose sur une architecture hybride à trois langages.

Chaque langage possède une responsabilité définie.

```text
                    FILEFORGE
                        |
              +---------+---------+
              |                   |
         Python App           Rust Core
              |                   |
         GUI / CLI          Processing Engine
              |                   |
              +---------+---------+
                        |
                    C Native
                        |
               Low-level Operations
```

### Répartition des langages

#### Python — Application & Intelligence

Python constitue la couche applicative.

Responsabilités :
- Interface graphique.
- Interface en ligne de commande.
- Gestion des paramètres.
- Orchestration des services.
- Téléchargements.
- Historique.
- Gestion des utilisateurs et des préférences.
- Communication avec le moteur Rust.

Technologies envisagées :
- Python 3
- CustomTkinter
- Typer
- Pytest
- PyO3

#### Rust — Core Engine

Rust constitue le cœur technique de FileForge.

Responsabilités :
- Détection des fichiers.
- Registry des convertisseurs.
- Planification des opérations.
- Gestion des tâches.
- Pipeline de traitement.
- Parallélisation.
- Gestion des ressources.
- Validation des opérations.
- Gestion des erreurs.
- Système de plugins.

Rust doit assurer la robustesse, la sécurité mémoire et les performances du moteur central.

Technologies envisagées :
- Rust
- Cargo
- PyO3

#### C — Native Processing Engine

C est utilisé pour les opérations bas niveau nécessitant un contrôle précis de la mémoire ou une intégration native.

Responsabilités :
- Analyse binaire.
- Manipulation de buffers.
- Lecture et écriture de données binaires.
- Parsers spécialisés.
- Traitements natifs optimisés.

Technologies envisagées :
- C
- CMake
- FFI / C ABI

C ne sera pas utilisé artificiellement : son intégration devra répondre à un besoin technique réel.

L'objectif est de lui donner une place importante dans le projet sans réimplémenter des bibliothèques déjà performantes comme FFmpeg ou libvips.

### Communication entre les langages

- Python ↔ Rust : PyO3.
- Rust ↔ C : FFI via une interface C ABI.

Cette approche permet de conserver une application cohérente sans créer trois programmes indépendants.

---

## 📁 Structure du projet

Structure cible envisagée :

```text
FileForge/
│
├── app/                         # Python
│   └── fileforge/
│       ├── cli/
│       ├── gui/
│       ├── services/
│       ├── api/
│       └── config/
│
├── engine/                      # Rust
│   ├── detector/
│   ├── registry/
│   ├── planner/
│   ├── scheduler/
│   ├── pipeline/
│   ├── validation/
│   └── plugins/
│
├── native/                      # C
│   ├── binary/
│   ├── buffers/
│   ├── parsers/
│   └── image/
│
├── converters/
│   ├── images/
│   ├── documents/
│   ├── audio/
│   ├── video/
│   ├── archives/
│   └── data/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── security/
│
├── docs/
│
├── scripts/
│
├── Cargo.toml
├── CMakeLists.txt
├── pyproject.toml
└── README.md
```

Cette structure est une cible architecturale. Elle pourra évoluer au fur et à mesure du développement.

---

## ⚙️ Fonctionnement général

Exemple : convertir une image inconnue en PNG.

1. L'utilisateur sélectionne un fichier dans l'interface Python.
2. Python transmet la demande au moteur Rust.
3. Rust analyse le fichier et identifie son format.
4. Le Registry recherche un convertisseur compatible.
5. Le Planner choisit une stratégie de traitement.
6. Le convertisseur ou un composant natif effectue l'opération.
7. Le moteur vérifie le résultat.
8. Python affiche le résultat à l'utilisateur.

Le composant C n'intervient que lorsqu'une opération bas niveau le justifie.

---

## 🔐 Sécurité

La sécurité fait partie intégrante de l'architecture.

Principes fondamentaux :

- Traitement local par défaut.
- Aucune télémétrie par défaut.
- Pas d'envoi automatique de fichiers vers un serveur distant.
- Vérification du type réel des fichiers.
- Validation des chemins d'accès.
- Protection contre l'écrasement accidentel.
- Limitation des tailles de fichiers et des ressources.
- Gestion sécurisée des fichiers temporaires.
- Extraction d'archives contre les attaques de type path traversal.
- Validation des URL téléchargées.
- Aucune exécution automatique de fichiers téléchargés.
- Analyse des fichiers inconnus sans les exécuter.

Les exécutables et fichiers potentiellement dangereux devront être inspectés dans un environnement isolé lorsque cela est nécessaire.

---

## 🧪 Tests et qualité

FileForge doit être développé avec une approche professionnelle.

Chaque composant important devra être testé.

Types de tests :
- Tests unitaires.
- Tests d'intégration Python/Rust/C.
- Tests de conversion.
- Tests de compatibilité des formats.
- Tests de fichiers malformés.
- Tests de sécurité.
- Tests de performance.
- Benchmarks.

Objectifs :
- Code maintenable.
- Interfaces clairement définies.
- Erreurs explicites.
- Résultats vérifiables.
- Documentation technique.
- Pas de régression lors de l'ajout de fonctionnalités.

---

## 🗺️ Roadmap

La progression est organisée en plusieurs grandes phases.

### Phase 1 — Fondations

- [ ] Définir l'architecture.
- [ ] Initialiser Python, Rust et C.
- [ ] Configurer les outils de build.
- [ ] Définir les interfaces entre les langages.
- [ ] Mettre en place les tests.
- [ ] Créer le premier prototype fonctionnel.

### Phase 2 — Native Engine (C)

- [ ] Lecture binaire.
- [ ] Manipulation de buffers.
- [ ] Analyse de signatures.
- [ ] Premiers parsers.
- [ ] Interfaces C ABI.
- [ ] Tests mémoire et sécurité.

### Phase 3 — Core Engine (Rust)

- [ ] File Detector.
- [ ] Converter Registry.
- [ ] Processing Planner.
- [ ] Task Scheduler.
- [ ] Pipeline Engine.
- [ ] Gestion des erreurs.
- [ ] Gestion de la progression.
- [ ] Intégration du code C.

### Phase 4 — Intégration Python

- [ ] Intégration PyO3.
- [ ] API interne.
- [ ] CLI.
- [ ] Services applicatifs.
- [ ] Gestion des paramètres.
- [ ] Communication avec le Core Engine.

### Phase 5 — Universal Inspector

- [ ] Détection des formats.
- [ ] Analyse des signatures.
- [ ] Hex Viewer.
- [ ] Extraction de chaînes.
- [ ] Métadonnées.
- [ ] Analyse des structures.
- [ ] Calcul des hash.
- [ ] Détection des fichiers inconnus.

### Phase 6 — Conversion

- [ ] Conversion d'images.
- [ ] Conversion de documents.
- [ ] Conversion audio.
- [ ] Conversion vidéo.
- [ ] Conversion de données.
- [ ] Gestion des archives.
- [ ] Vérification des résultats.

### Phase 7 — Downloader

- [ ] Intégration de yt-dlp.
- [ ] Intégration de FFmpeg.
- [ ] Téléchargement audio.
- [ ] Téléchargement vidéo.
- [ ] Sélection de qualité.
- [ ] Gestion de la progression.
- [ ] Conversion après téléchargement.

### Phase 8 — Reverse Engineering

- [ ] Analyse ELF.
- [ ] Analyse des exécutables.
- [ ] Extraction de chaînes.
- [ ] Analyse des sections.
- [ ] Désassemblage.
- [ ] Intégration d'outils de décompilation.

### Phase 9 — Optimisation et automatisation

- [ ] Compression.
- [ ] Détection de doublons.
- [ ] Traitement par lots.
- [ ] Parallélisation.
- [ ] File d'attente.
- [ ] Workflows.
- [ ] Système de plugins.

### Phase 10 — FileForge Studio

- [ ] Dashboard.
- [ ] Convert.
- [ ] Downloader.
- [ ] Universal Inspector.
- [ ] Hex / Binary Viewer.
- [ ] Metadata Studio.
- [ ] Reverse Engineering.
- [ ] Optimizer.
- [ ] Batch.
- [ ] Workflows.
- [ ] History.
- [ ] Settings.

---

## 🎯 Objectifs à long terme

L'objectif est de construire un logiciel conséquent, avec une architecture suffisamment solide pour accueillir de nouvelles fonctionnalités sans devoir tout réécrire.

Estimation de travail indicative :

**Environ 1 000 heures de développement**, avec une possibilité de dépasser ce volume si le reverse engineering et le système de plugins deviennent particulièrement avancés.

Répartition indicative du travail :

| Domaine | Temps estimé |
|---|---:|
| Architecture et fondations | 60 h |
| Native Engine (C) | 120 h |
| Core Engine (Rust) | 180 h |
| Intégration Python/Rust/C | 70 h |
| Détection et inspection | 100 h |
| Conversion | 120 h |
| Plugins et optimisation | 100 h |
| Batch et workflows | 70 h |
| Interface Studio | 100 h |
| Sécurité, tests et benchmarks | 80 h |
| **Total** | **1 000 h** |

Ces estimations sont des objectifs de planification, pas des délais garantis. Les tests et la sécurité seront travaillés tout au long du développement.

---

## 🧠 Principes de développement

FileForge suivra quelques principes essentiels :

1. **Modularité :** chaque moteur doit pouvoir évoluer indépendamment.
2. **Maintenabilité :** privilégier un code lisible et bien structuré.
3. **Performance :** utiliser le bon langage pour le bon problème.
4. **Sécurité :** ne jamais faire confiance à un fichier inconnu.
5. **Extensibilité :** faciliter l'ajout de formats et de convertisseurs.
6. **Confidentialité :** privilégier le traitement local.
7. **Fiabilité :** vérifier les résultats des opérations.
8. **Simplicité :** éviter la complexité inutile.

---

## 💡 Philosophie du projet

FileForge est autant un projet d'ingénierie logicielle qu'un projet d'apprentissage approfondi.

Il doit permettre de développer une véritable maîtrise de :

- Python pour les applications et l'orchestration.
- Rust pour les moteurs performants et robustes.
- C pour la programmation bas niveau et la manipulation mémoire.
- L'interopérabilité entre plusieurs langages.
- L'architecture logicielle.
- Le traitement de données binaires.
- La sécurité et les performances.

L'objectif n'est pas simplement de terminer une application.

**L'objectif est de construire un logiciel ambitieux, utile, évolutif et techniquement solide.**

---

*FileForge — Understand. Process. Transform.*