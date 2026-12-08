 <div align="center">

<img src="./Images/uncaged.jpg" alt="Logo Uncaged" width="220">

# UNCAGED

### Reprendre le contrôle de notre matériel. Libérer notre technologie.

**Projet d'ingénierie inversée appliqué au projet PIAF**  
*Projet d'Intelligence Artificielle appliquée à la Faune*

[![License: AGPL v3](https://img.shields.io/badge/License-AGPL%20v3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
![Python](https://img.shields.io/badge/Python-Automatisation-3776AB?logo=python&logoColor=white)
![FFmpeg](https://img.shields.io/badge/FFmpeg-Video%20Processing-007808?logo=ffmpeg&logoColor=white)
![AI](https://img.shields.io/badge/AI-Local%20Inference-8B5CF6)
![Status](https://img.shields.io/badge/Project-Research-orange)

**Notre matériel. Notre code. Notre liberté.**

</div>

---

## À propos

**Uncaged** est un projet d'ingénierie inversée dont l'objectif est de reprendre le contrôle de caméras connectées, en s'affranchissant des logiciels propriétaires et des services cloud imposés par les fabricants.

Développé dans le cadre du projet PIAF, il associe électronique, informatique embarquée, programmation et cybersécurité.

Le travail porte notamment sur l'étude d'une caméra d'observation des oiseaux **Sanilu BF002**, la récupération de ses enregistrements vidéo et l'analyse de son environnement matériel et logiciel.

Le projet s'inscrit dans une démarche de liberté numérique, de maîtrise des données et de réutilisation du matériel existant.

## Le projet en quelques chiffres

| Indicateur | Valeur |
|:---|:---|
| Matériel étudié | Sanilu BF002 |
| Données analysées | Plus de 500 Go |
| Format propriétaire étudié | `.media` |
| Codec vidéo identifié | H.265 / HEVC |
| Format de sortie | MP4 |
| Traitement vidéo | Python + FFmpeg |
| IA utilisée | Qwen 3.8 27B |
| Exécution IA | Locale |

---

## Travaux réalisés

Le travail effectué en décembre 2026 dans le cadre d'une période de stage au Lycée Louis de Cormontaigne s'est organisé autour de deux axes principaux.

### 01 — Récupération des enregistrements vidéo

<img src="./Images/image_pc_erreur.jpg" alt="Problème de lecture des fichiers vidéo" width="100%">

La caméra utilise un format d'enregistrement `.media` qui n'est pas directement exploitable avec les lecteurs vidéo classiques.

Nous avons étudié les fichiers présents sur la carte microSD afin de comprendre leur structure et de récupérer les séquences vidéo.

L'analyse a porté sur plus de **500 Go de données**. Une grande partie des enregistrements correspondait à des détections sans intérêt pour l'observation ornithologique : mouvements de végétation, passages à distance ou activités autour de la mangeoire.

<img src="./Images/faux_positif.jpg" alt="Exemple de détection sans oiseau" width="100%">

**Travaux effectués :**

- Identification du format propriétaire `.media`.
- Analyse de la structure des fichiers.
- Identification de l'encodage H.265 / HEVC.
- Identification de l'en-tête spécifique aux fichiers.
- Développement d'un programme Python utilisant FFmpeg.
- Conversion automatique des enregistrements en MP4.
- Exploration récursive des dossiers et sous-dossiers.
- Centralisation des vidéos converties dans un répertoire dédié.

### 02 — Intelligence artificielle locale

<img src="./Images/qwen_image.jpg" alt="Utilisation de Qwen en local" width="100%">

Pour accompagner l'analyse des enregistrements, nous avons utilisé un modèle d'intelligence artificielle exécuté localement.

**Qwen 3.8 27B**, lancé avec LM Studio Bionic, nous a assistés dans le travail d'analyse et d'identification des séquences présentant un intérêt.

Cette approche permet de travailler avec les données localement, sans dépendre systématiquement de services d'intelligence artificielle hébergés à l'extérieur.

---

## Matériel étudié : Sanilu BF002

<img src="./Images/carte_mere.jpg" alt="Carte électronique de la caméra BF002" width="100%">

La Sanilu BF002 est une caméra connectée conçue pour être intégrée à une mangeoire à oiseaux.

Elle dispose d'une batterie rechargeable, d'une connexion Wi-Fi, d'un système de détection de mouvement et d'un dispositif de vision nocturne.

Son fonctionnement repose sur un environnement logiciel propriétaire associé à l'application mobile Bird Lover.

### Identification

| Élément | Information |
|:---|:---|
| Marque | Sanilu |
| Modèle | BF002 |
| Référence commerciale | 3278 |
| Fabricant déclaré FCC | Guangdong Pine Lake Technology Co., Ltd. |
| Modèle OEM identifié | Fuwei Global EC-20 |
| FCC ID | `2A5LX-BF002` |
| FCC ID OEM | `2A297EC-20` |
| Certification canadienne | `30362-BF002` |
| Pays de fabrication | Chine |

### Caractéristiques techniques

| Caractéristique | Spécification |
|:---|:---|
| Résolution vidéo | Full HD 1920 × 1080 |
| Capteur | 2 mégapixels |
| Champ de vision | 130° |
| Vision nocturne | 6 LED infrarouges |
| Détection de mouvement | PIR |
| Détection de luminosité | Oui |
| Audio | Microphone et haut-parleur |
| Connectivité | Wi-Fi 2,4 GHz |
| Stockage | Carte microSD |
| Batterie | Lithium-ion 5 200 mAh |
| Alimentation | 5 V / 2 A |
| Connectique | USB-C |
| Recharge solaire | Compatible |

### Architecture matérielle et logicielle

Les investigations ont permis d'identifier plusieurs pistes techniques. Certaines restent à confirmer par une analyse matérielle approfondie.

| Élément | Identification | État |
|:---|:---|:---|
| SoC | Ingenic T31 | À confirmer |
| Architecture | MIPS | À confirmer |
| Système | Linux embarqué | Présumé |
| Écosystème | Tuya | Probable |
| Firmware | Propriétaire | Identifié |
| Application | Bird Lover | Identifiée |
| Conteneur vidéo | `.media` | Analysé |
| Métadonnées | `.info` JSON | Identifiées |
| Version du conteneur | 3 | Observée |
| Codec | H.265 / HEVC | Identifié |
| RTSP | Non documenté | À étudier |
| ONVIF | Non documenté | À étudier |
| Firmware alternatif | OpenIPC / Thingino | À étudier |

> **Note technique :** les références exactes du SoC, du capteur CMOS, du chipset Wi-Fi et de la mémoire flash ne sont pas encore confirmées sur l'exemplaire étudié. Les caractéristiques commerciales ne doivent pas être confondues avec les mesures matérielles.

---

## Problématiques techniques rencontrées

Plusieurs difficultés ont nécessité des recherches et des adaptations techniques.

| Problématique | Travail effectué |
|:---|:---|
| Format vidéo propriétaire | Analyse de la structure `.media` |
| En-tête spécifique | Adaptation du traitement avant conversion |
| Volume important | Traitement de plus de 500 Go |
| Faux positifs | Identification des séquences sans intérêt |
| Arborescence complexe | Exploration récursive des dossiers |
| Formats CSV | Adaptation des traitements AWK |
| Fins de ligne | Correction des incompatibilités de formats |
| Gestion mémoire | Optimisation du traitement des transitions vidéo |

---

## Technologies utilisées

| Technologie | Utilisation |
|:---|:---|
| Python | Automatisation et traitement des fichiers |
| FFmpeg | Conversion vidéo |
| FFprobe | Analyse des caractéristiques vidéo |
| AWK | Traitement et sélection des données |
| LM Studio Bionic | Exécution locale de modèles IA |
| Qwen 3.8 27B | Assistance par intelligence artificielle |
| H.265 / HEVC | Codec vidéo d'origine |

---

## Objectifs techniques

Le projet d'ingénierie inversée de la BF002 vise également à étudier les possibilités de remplacement de son environnement logiciel propriétaire.

Les axes de recherche comprennent :

- Identification et cartographie des composants électroniques.
- Analyse du firmware d'origine.
- Étude des interfaces de communication.
- Exploration des possibilités d'accès aux flux vidéo locaux.
- Recherche d'un firmware libre compatible.
- Réduction de la dépendance aux services cloud.
- Préservation des fonctionnalités énergétiques de la caméra.
- Intégration avec l'environnement d'intelligence artificielle du projet PIAF.
- Publication des outils et de la documentation technique sous licence libre.

---

## Ressources documentaires

Les ressources suivantes ont servi de base aux investigations sur le matériel.

| Ressource | Description |
|:---|:---|
| [Sanilu](https://sanilu.ch/products/kamera-zur-vogelbeobachtung) | Fiche commerciale du produit |
| [FCC – BF002](https://fccid.io/2A5LX-BF002) | Dossier de certification |
| [FCC – EC-20](https://fccid.io/2A297EC-20) | Dossier du modèle OEM |
| [Photographies internes](https://fccid.io/2A297EC-20/Internal-Photos/Internal-Photos-5539125) | Documentation photographique du matériel |

---

## Équipe du projet

<div align="center">

| Membre | Rôle |
|:---|:---|
| **Matthieu Farcot** | Développeur senior et responsable du projet |
| **Moadh Kamel** | Développeur junior — Élève de première Bac Pro CIEL |

**Lycée Louis de Cormontaigne — Metz**

</div>

---

## Licence

Ce projet est distribué sous licence **GNU Affero General Public License v3.0 (AGPL-3.0)**.

Cette licence garantit notamment la liberté d'utiliser, d'étudier, de modifier et de redistribuer le logiciel, y compris dans le cadre de services accessibles par réseau, sous réserve des obligations de la licence.

Consultez le fichier [`LICENSE`](./LICENSE) pour obtenir le texte complet.

---

<div align="center">

**UNCAGED**

*Notre matériel. Notre code. Notre liberté.*

Projet PIAF — Lycée Louis de Cormontaigne, Metz

</div>
