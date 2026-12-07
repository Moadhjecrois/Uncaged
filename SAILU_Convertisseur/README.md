# SAILU Media Converter

**Convertisseur de fichiers vidéo `.media` de caméras SAILU vers le format MP4.**

Ce projet permet de récupérer et de convertir des enregistrements issus de caméras SAILU dont les fichiers vidéo utilisent un format `.media` non directement exploitable par la plupart des lecteurs vidéo.

L'objectif est de rendre ces enregistrements lisibles sur Windows, sans modifier les fichiers originaux.

## Fonctionnalités

- Conversion des fichiers `.media` vers `.mp4`.
- Sélection individuelle ou multiple de fichiers.
- Analyse d'un dossier source.
- Interface graphique Windows.
- Utilisation de FFmpeg pour le traitement vidéo.
- Conservation des fichiers originaux.
- Détection du flux vidéo HEVC/H.265.
- Gestion de l'en-tête propriétaire présent dans les échantillons analysés.

## Fonctionnement technique

L'analyse des fichiers `.media` a permis d'identifier un flux vidéo encodé en **HEVC/H.265**.

Les échantillons étudiés présentent une structure particulière :

1. Un en-tête propriétaire de 24 octets.
2. Un flux vidéo HEVC contenant notamment les structures VPS, SPS et PPS.
3. Les données vidéo encodées.

Le convertisseur vérifie la présence du marqueur HEVC VPS à l'emplacement attendu. Si nécessaire, il recherche ce marqueur dans les 1 024 premiers octets du fichier.

Une fois le flux identifié, FFmpeg est utilisé pour effectuer la conversion vers un fichier MP4.

## Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Application et interface graphique |
| Tkinter | Interface Windows |
| FFmpeg | Analyse et conversion vidéo |
| HEVC / H.265 | Format vidéo source |
| MP4 / H.264 | Format de sortie |

## Installation

### Prérequis

- Windows 10 ou Windows 11
- Python 3
- Tkinter
- FFmpeg accessible depuis le PATH

Vérifier l'installation de FFmpeg depuis PowerShell :

```powershell
ffmpeg -version
```

### Lancement

1. Télécharger ou cloner le dépôt.
2. Décompresser les fichiers.
3. Vérifier que Python et FFmpeg sont installés.
4. Lancer `Lancer.bat`.
5. Ajouter les fichiers `.media` ou sélectionner un dossier.
6. Démarrer la conversion.

## Structure du projet

```text
SAILU-Media-Converter/
│
├── SAILU_Convertisseur.py
├── Lancer.bat
└── README.md
```

## Résultats et observations

Sur les échantillons analysés :

- Résolution vidéo observée : 1920 × 1080.
- Codec source : HEVC / H.265.
- Cadence observée : 15 images/seconde.
- En-tête identifié : 24 octets.
- Présence de structures HEVC VPS, SPS et PPS.
- Aucune piste audio détectée dans l'échantillon étudié.

Ces caractéristiques correspondent aux fichiers testés et ne sont pas garanties pour toutes les versions de caméras ou tous les enregistrements.

## Limites connues

- La structure exacte du format propriétaire reste à confirmer sur davantage d'échantillons.
- La cadence vidéo peut varier selon les enregistrements.
- La gestion d'une éventuelle piste audio reste à étudier.
- Le comportement peut différer selon le firmware de la caméra.

## Protection des données

Le convertisseur traite les fichiers sélectionnés sur l'ordinateur de l'utilisateur avec FFmpeg.

Les fichiers originaux ne sont pas modifiés par le processus de conversion. Il est recommandé de conserver une copie des enregistrements sources.

## Licence


# Matthieu Farcot : Développeur senior et responsable du projet
#                    Lycée Louis de Cormontaigne – Metz
# Moadh Kamel      : Développeur junior, élève de première Bac Pro CIEL
#                    Lycée Louis de Cormontaigne – Metz
#
# Année : 2026
# Licence : GNU Affero General Public License v3.0 (AGPL-3.0-only)
# SPDX-License-Identifier: AGPL-3.0-only
© 2026 Moadh KAMEL — Tous droits réservés.