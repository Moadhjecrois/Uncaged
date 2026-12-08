<img src="./Images/uncaged.jpg" alt="Logo Uncaged" width="440">

[![License: AGPL v3](https://img.shields.io/badge/License-AGPL%20v3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
![Python](https://img.shields.io/badge/Python-Automatisation-3776AB?logo=python&logoColor=white)
![FFmpeg](https://img.shields.io/badge/FFmpeg-Video%20Processing-007808?logo=ffmpeg&logoColor=white)
![AI](https://img.shields.io/badge/AI-Local-8B5CF6)
![Status](https://img.shields.io/badge/Project-Research-orange)
![Reverse-Engineering](https://img.shields.io/badge/reverse%20Engineering-orange)


# UNCAGED

**Tout a commencé avec une mangeoire à oiseaux.**


*Dans le cadre du [projet PIAF](https://www.lycee-cormontaigne-metz.fr/2026/06/16/piaf-les-cordees-de-la-reussite-prennent-leur-envol/), le lycée Louis de Cormontaigne de Metz utilise l'intelligence artificielle pour observer et identifier les oiseaux présents dans son environnement.*


*Mais derrière une simple caméra connectée se cache un écosystème propriétaire : formats vidéo non documentés, dépendance au cloud, accès restreint aux flux vidéo et firmware fermé.*


*Comment exploiter pleinement un matériel dont nous ne maîtrisons pas le fonctionnement ?*


*Plutôt que de remplacer la caméra, nous avons décidé de la comprendre, de la démonter, d'analyser ses logiciels et de développer nos propres outils.*


*C'est ainsi qu'est né Uncaged, un projet pédagogique d'ingénierie inversée.*


*Notre ambition : transformer un objet connecté fermé en un dispositif ouvert, documenté, maîtrisable et indépendant des services de son fabricant.*


**Notre matériel. Notre code. Notre liberté.**

### Reprendre le contrôle de notre matériel. Libérer notre technologie.

**PIAF = Projet d'Intelligence Artificielle appliquée à la Faune**


---

## À propos

**Uncaged** est un projet d'ingénierie inversée dont l'objectif est de reprendre le contrôle de caméras connectées, en s'affranchissant des logiciels propriétaires et des services cloud imposés par les fabricants.

Développé dans le cadre du projet PIAF, il associe électronique, informatique embarquée, programmation et cybersécurité.

Le travail porte notamment sur l'étude d'une caméra d'observation des oiseaux **Sanilu BF002**, la récupération de ses enregistrements vidéo et l'analyse de son environnement matériel et logiciel.

Le projet s'inscrit dans une démarche de liberté numérique, de maîtrise des données et de réutilisation du matériel existant.

## Learning by Hacking — Apprendre en Bidouillant

Uncaged est aussi une expérimentation pédagogique menée au sein du lycée Louis de Cormontaigne de Metz.

Le projet place un élève de Bac Pro CIEL dans une situation réelle de recherche et de développement, confronté à des problématiques techniques pour lesquelles aucune solution prédéfinie n'est disponible.

La démarche repose sur l'expérimentation, l'autonomie, la formulation d'hypothèses, l'analyse des échecs, la documentation technique et le partage des connaissances.

L'objectif n'est pas simplement de faire fonctionner une caméra autrement, mais de comprendre son fonctionnement et d'acquérir les compétences nécessaires pour maîtriser les technologies qui nous entourent.

## Le projet

| Indicateur | Valeur |
|:---|:---|
| Matériel étudié | Sanilu BF002 |
| Données analysées | Plus de 500 Go |
| Format propriétaire étudié | `.media` |
| Codec vidéo identifié | H.265 / HEVC |
| Format de sortie | MP4 |
| Traitement vidéo | Python + FFmpeg |
| IA  utilisée (traitement vidéos, ...) | Qwen 3.8 27B |
| Exécution IA | Locale |

---

## Pourquoi libérer cette caméra ?


![Logo App](./Images/logo_bird_lover.jpg)

L’analyse de la [politique de confidentialité de l’application Bird Lover](https://qin.tuyacn.com/app-agreement/en/979367405/v1.0.0/1/smart/app/package/979367405/privacyUrl_1654071894161.html)  (lien vérifié le 7 décembre 2026) révèle un périmètre de collecte de données dépassant largement les besoins d’un dispositif d’observation de la faune : informations relatives aux applications installées sur le smartphone, géolocalisation, données d’utilisation, personnalisation publicitaire et possibilité de transferts internationaux de données.


À ces enjeux de confidentialité s’ajoutent des contraintes techniques : firmware propriétaire, formats vidéo fermés, absence d’interfaces ouvertes documentées et dépendance aux services du fabricant.


Dans un contexte éducatif, ces limitations soulèvent des questions fondamentales de protection des données, de cybersécurité, d’interopérabilité et de souveraineté numérique.


Le projet Uncaged entend apporter une réponse concrète à ces problématiques par l’ingénierie inversée, l’utilisation de standards ouverts et de logiciels libres et la maîtrise locale des traitements et des données.


### Problématiques identifiées

- Dépendance à une application propriétaire.
- Absence d’interface de programmation ouverte documentée.
- Difficulté d’exploitation des enregistrements vidéo.
- Absence d’accès documenté aux flux vidéo locaux.
- Absence d’accès documenté au système embarqué.
- Mécanismes de mise à jour du firmware non documentés.
- Interopérabilité limitée avec des solutions tierces.

### Objectifs techniques d’Uncaged

- Identification et cartographie des composants électroniques.
- Rétro-ingénierie matérielle et logicielle.
- Analyse du format vidéo propriétaire `.media`.
- Développement d’un convertisseur vidéo libre.
- Extraction et analyse du firmware d’origine.
- Récupération des flux vidéo locaux.
- Installation ou développement d’un firmware libre.
- Suppression des dépendances aux services cloud.
- Préservation des fonctionnalités de gestion énergétique.
- Intégration au système d’intelligence artificielle PIAF.
- Publication du code source et de la documentation technique sous licence libre.

### Ressources techniques

- [Fiche commerciale Sanilu](https://sanilu.ch/products/kamera-zur-vogelbeobachtung)
- [Dossier de certification FCC – BF002](https://fccid.io/2A5LX-BF002)
- [Dossier de certification FCC – EC-20](https://fccid.io/2A297EC-20)
- [Photographies internes du modèle d’origine](https://fccid.io/2A297EC-20/Internal-Photos/Internal-Photos-5539125)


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

## Tutoriel : Utiliser SAILU Converter V4

**SAILU Converter V4** est l'outil développé dans le cadre du projet Uncaged pour scanner une carte microSD (ou un dossier local) et convertir automatiquement les enregistrements propriétaires `.media` au format standard `.mp4`[cite: 1, 7].

### 1. Sélectionner le dossier source

<img src="./Images/tuto_app_01.jpg" alt="Interface d'accueil de SAILU Converter V4" width="100%">

Lancez **SAILU Converter V4**, puis cliquez sur **Choisir la racine** dans l'encadré *Carte SD / Dossier source*[cite: 1].

<img src="./Images/tuto_app_02.jpg" alt="Sélection du dossier dans l'explorateur Windows" width="100%">

Dans la fenêtre de l'explorateur de fichiers, sélectionnez le répertoire contenant les enregistrements (ou la racine de la carte microSD), puis validez en cliquant sur **Sélectionner un dossier**[cite: 2].

### 2. Scanner le dossier

<img src="./Images/tuto_app_03.jpg" alt="Résultat du scan récursif dans SAILU Converter V4" width="100%">

Vérifiez le chemin affiché dans le champ source, puis cliquez sur **SCANNER TOUT LE DOSSIER**[cite: 3].

- Le compteur **Détectées** indique le nombre total de fichiers `.media` trouvés dans l'arborescence[cite: 3, 7].
- Le **Journal en direct** affiche le chemin du répertoire de sortie prévu (`...\MP4`)[cite: 3].

### 3. Lancer la conversion et suivre l'avancement

<img src="./Images/tuto_app_04.jpg" alt="Lancement de la conversion avec le bouton Convertir tout" width="100%">

Cliquez sur **CONVERTIR TOUT** pour démarrer le traitement par lots[cite: 4].

<img src="./Images/tuto_app_04 (1).png" alt="Barre de progression globale et journal en direct" width="100%">

Pendant l'opération, la **Progression globale**, l'indicateur de trame en cours (ex. `0000.media | frame=29`) et le **Journal en direct** permettent de suivre l'état du traitement en temps réel[cite: 5].

<img src="./Images/tuto_app_05.jpg" alt="Fenêtre de confirmation de fin de conversion" width="100%">

À la fin du traitement, une fenêtre récapitulative affiche le bilan (*Réussies*, *Erreurs*, *Ignorées*)[cite: 6]. Cliquez sur **OK**[cite: 6].

### 4. Récupérer les vidéos MP4

<img src="./Images/tuto_app_06.jpg" alt="Création du sous-dossier MP4 dans le répertoire source" width="100%">

Un sous-dossier **`MP4`** est automatiquement créé dans le répertoire source, sans modifier les fichiers `.media` et `.info` d'origine[cite: 7].

<img src="./Images/tuto_app_final.jpg" alt="Fichiers vidéo convertis au format MP4 et fichier d'état JSON" width="100%">

Ce dossier contient l'ensemble des vidéos converties au format `.mp4` ainsi que le fichier `.sailu_state.json` assurant le suivi des conversions déjà effectuées[cite: 8].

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

| Élément | Identification |
|---|---|
| SoC (System on Chip) | Ingenic T31 – à confirmer |
| Architecture processeur | MIPS, si T31 confirmé |
| Système d’exploitation | Linux embarqué présumé |
| Écosystème logiciel | Tuya, fortement probable |
| Firmware | Propriétaire |
| Application mobile | Bird Lover (iOS / Android) |
| Format d’enregistrement | `.media` – conteneur propriétaire |
| Métadonnées | Fichiers `.info` au format JSON |
| Version du conteneur observée | 3 |
| Codec vidéo | H.265 / HEVC |
| Accès RTSP | Non documenté |
| Accès ONVIF | Non documenté |
| Communication USB | Aucun périphérique détecté lors des essais |
| Firmware alternatif envisagé | OpenIPC / Thingino |

**État des investigations :** les références exactes du processeur, du capteur CMOS, du chipset Wi-Fi et de la mémoire flash restent à confirmer par l’analyse du circuit imprimé. Les caractéristiques commerciales et les hypothèses matérielles ne constituent pas toutes des mesures vérifiées sur l’exemplaire étudié.
