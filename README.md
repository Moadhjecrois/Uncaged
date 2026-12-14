# 🔓 UNCAGED

### Reprendre le contrôle. Comprendre la technologie. Libérer le matériel.

<p align="center">
  <img src="./Images/uncaged.jpg" alt="Logo officiel Uncaged" width="420">
</p>

<p align="center">
  <strong>Un projet pédagogique développé dans le cadre du projet PIAF</strong><br>
  Lycée Louis de Cormontaigne — Metz
</p>

<p align="center">
  <a href="https://www.gnu.org/licenses/agpl-3.0.html">
    <img src="https://img.shields.io/badge/License-AGPL--3.0-blue.svg" alt="Licence AGPL-3.0">
  </a>
  <img src="https://img.shields.io/badge/Python-Automation-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/FFmpeg-Video%20Processing-007808?logo=ffmpeg&logoColor=white" alt="FFmpeg">
  <img src="https://img.shields.io/badge/AI-Qwen-8B5CF6" alt="Intelligence artificielle">
  <img src="https://img.shields.io/badge/Hardware-Reverse%20Engineering-orange" alt="Reverse Engineering">
  <img src="https://img.shields.io/badge/Firmware-OpenIPC-00ADD8" alt="OpenIPC">
</p>

<p align="center">
  <a href="#1-le-projet">Le projet</a> ·
  <a href="#2-les-objectifs">Objectifs</a> ·
  <a href="#5-intelligence-artificielle">Intelligence artificielle</a> ·
  <a href="#6-sailu-converter-v4">SAILU Converter</a> ·
  <a href="#8-etude-du-materiel">Hardware</a> ·
  <a href="#16-reprogrammation-de-la-camera--du-firmware-proprietaire-a-openipc">Reprogrammation</a>
</p>

---

> **Notre matériel. Notre code. Notre liberté.**

Tout a commencé avec une mangeoire à oiseaux.

Dans le cadre du projet PIAF — Projet d'Intelligence Artificielle appliquée à la Faune — le lycée Louis de Cormontaigne de Metz explore les possibilités offertes par l'intelligence artificielle pour observer, identifier et étudier les oiseaux.

Mais derrière une simple caméra connectée se cache un écosystème technologique beaucoup plus complexe.

Des formats vidéo propriétaires, un firmware fermé, une application dépendante de services externes et des données difficiles à exploiter.

Pourquoi dépendre entièrement d'un fabricant lorsque nous pouvons essayer de comprendre et de maîtriser notre propre matériel ?

Plutôt que de remplacer la caméra, nous avons choisi de l'étudier.

Nous avons commencé par analyser ses fichiers, comprendre ses enregistrements vidéo, développer nos propres outils de conversion, expérimenter l'intelligence artificielle locale et explorer son architecture électronique.

C'est ainsi qu'est né **Uncaged**.

---

# Sommaire

1. [Le projet](#1-le-projet)
2. [Les objectifs](#2-les-objectifs)
3. [Une démarche pédagogique](#3-une-demarche-pedagogique)
4. [Architecture générale](#4-architecture-generale)
5. [Intelligence artificielle](#5-intelligence-artificielle)
6. [SAILU Converter V4](#6-sailu-converter-v4)
7. [Analyse des fichiers vidéo](#7-analyse-des-fichiers-video)
8. [Étude du matériel](#8-etude-du-materiel)
9. [Architecture électronique](#9-architecture-electronique)
10. [Analyse du système embarqué](#10-analyse-du-systeme-embarque)
11. [Technologies utilisées](#11-technologies-utilisees)
12. [Difficultés et enseignements](#12-difficultes-et-enseignements)
13. [Perspectives](#13-perspectives)
14. [Équipe](#14-equipe)
15. [Documentation et licence](#15-documentation-et-licence)
16. [Reprogrammation de la caméra : du firmware propriétaire à OpenIPC](#16-reprogrammation-de-la-camera--du-firmware-proprietaire-a-openipc)

---

# 1. Le projet

Uncaged est un projet d'ingénierie inversée appliqué aux objets connectés, à l'intelligence artificielle et à l'observation de la biodiversité.

Il est développé dans le cadre du projet PIAF au lycée Louis de Cormontaigne de Metz.

Le projet consiste à étudier une caméra connectée destinée à l'observation des oiseaux afin de comprendre son fonctionnement et de développer des solutions indépendantes de son environnement logiciel d'origine.

Nous travaillons sur plusieurs domaines :

| Domaine | Objectif |
|---|---|
| Reverse engineering | Comprendre un matériel propriétaire |
| Informatique embarquée | Étudier le système et le firmware |
| Traitement vidéo | Récupérer et convertir les enregistrements |
| Intelligence artificielle | Analyser les images et reconnaître les oiseaux |
| Automatisation | Développer des outils de traitement |
| Électronique | Étudier les composants de la caméra |
| Documentation | Partager les découvertes et les résultats |

L'idée n'est pas simplement de faire fonctionner une caméra différemment.

Nous souhaitons comprendre toute la chaîne technologique : de la capture d'une image par le capteur jusqu'à son exploitation par un modèle d'intelligence artificielle.

---

# 2. Les objectifs

Notre objectif principal est de reprendre progressivement le contrôle d'un objet connecté propriétaire.

### Objectifs logiciels

- Récupérer les enregistrements de la caméra.
- Comprendre le format des fichiers `.media`.
- Développer un convertisseur indépendant.
- Automatiser le traitement des vidéos.
- Exploiter les enregistrements sans dépendre systématiquement de l'application d'origine.

### Objectifs liés à l'intelligence artificielle

- Analyser les images avec une IA locale.
- Détecter la présence d'oiseaux.
- Étudier les possibilités d'identification des espèces.
- Réduire les faux positifs.
- Constituer une base de données d'observations.

### Objectifs matériels

- Identifier les composants électroniques.
- Étudier le SoC et la mémoire Flash.
- Comprendre l'architecture de la carte.
- Sauvegarder le firmware d'origine.
- Étudier les possibilités d'utiliser un firmware alternatif comme OpenIPC.

### Objectif final

Construire un environnement aussi indépendant que possible du fabricant, documenté et évolutif.

---

# 3. Une démarche pédagogique

## Learning by Hacking — Apprendre en expérimentant

Uncaged est avant tout une expérimentation pédagogique.

Le projet place les participants dans une situation réelle de recherche et de développement.

Contrairement à un exercice classique, les problèmes rencontrés ne disposent pas nécessairement d'une solution connue.

Il faut observer, chercher, expérimenter, se tromper, comprendre les erreurs et recommencer.

Cette démarche permet de travailler sur des compétences concrètes :

- Programmation et automatisation en Python.
- Analyse de fichiers binaires.
- Utilisation d'outils de traitement multimédia.
- Intelligence artificielle et vision par ordinateur.
- Électronique et composants embarqués.
- Analyse de systèmes Linux.
- Documentation technique.
- Diagnostic et résolution de problèmes.

L'objectif n'est pas uniquement d'obtenir un résultat : c'est de comprendre comment et pourquoi il fonctionne.

---

# 4. Architecture générale

Pour comprendre Uncaged, il faut d'abord comprendre le parcours d'une vidéo.

La caméra capture son environnement et enregistre des séquences sur une carte microSD.

Ces enregistrements sont ensuite récupérés, convertis et préparés avant de pouvoir être analysés par l'intelligence artificielle.

## Architecture du projet

```text
              ENVIRONNEMENT NATUREL
                         |
                         v
               CAMÉRA SANILU BF002
                         |
                   Capture vidéo
                         |
                         v
                    CARTE SD
                         |
                  Fichiers .media
                         |
                         v
                SAILU CONVERTER
                   Python + FFmpeg
                         |
                         v
                    Fichiers MP4
                         |
                         v
                 EXTRACTION IMAGES
                         |
                         v
                    IA LOCALE
                       Qwen
                         |
                         v
                 ANALYSE VISUELLE
                         |
             +-----------+-----------+
             |                       |
             v                       v
        Oiseau détecté       Autre élément
             |                       |
             v                       v
        Identification         Analyse / Filtrage
             |                       |
             +-----------+-----------+
                         |
                         v
                    RÉSULTATS
               Observation / Étude
```

Cette architecture représente le fonctionnement général visé par le projet. Certaines étapes restent expérimentales.

---

# 5. Intelligence artificielle

<p align="center">
  <img src="./Images/qwen_image.jpg" alt="Expérimentation avec Qwen" width="85%">
</p>

L'intelligence artificielle constitue une partie importante du projet.

Après avoir récupéré les vidéos, nous pouvons commencer à exploiter leur contenu.

L'objectif est de permettre à une IA d'analyser les images capturées par la caméra afin de déterminer si un oiseau est présent et, lorsque les informations visuelles le permettent, d'aider à son identification.

## 5.1 Pourquoi utiliser une IA locale ?

L'utilisation d'une intelligence artificielle locale présente plusieurs avantages :

- Les images peuvent être analysées directement sur notre machine.
- Il n'est pas nécessaire d'envoyer systématiquement les vidéos vers un service cloud.
- Les données restent sous notre contrôle.
- Nous pouvons expérimenter différents modèles.
- Le traitement peut être automatisé.

## 5.2 Qwen

Qwen est une famille de modèles d'intelligence artificielle développée par Alibaba Cloud.

Certains modèles sont multimodaux et peuvent travailler avec du texte et des images.

C'est cette capacité qui nous intéresse.

Un modèle compatible avec la vision peut recevoir une photographie et produire une description de son contenu.

## 5.3 Exemple d'analyse

Question envoyée au modèle :

```text
Analyse cette photographie.

1. Un oiseau est-il visible ?
2. Décris les caractéristiques visibles.
3. Décris sa position dans l'image.
4. Indique les éléments permettant éventuellement
   de proposer une identification.
5. Si l'image ne permet pas une identification fiable,
   indique que l'espèce est incertaine.

Ne donne pas de réponse inventée.
```

Exemple de structure de résultat :

```json
{
  "bird_present": true,
  "description": "Petit oiseau visible sur une mangeoire",
  "position": "centre",
  "species": "indeterminee",
  "analysis_status": "to_review"
}
```

Cette structure est illustrative et peut être adaptée au logiciel.

## 5.4 Extraction des images

Une vidéo est composée d'une succession d'images appelées frames.

Nous pouvons donc sélectionner certaines images pour les transmettre au modèle.

Exemple :

```bash
ffmpeg -i video.mp4 -vf fps=1 images/frame_%04d.jpg
```

Cette commande extrait une image par seconde.

La fréquence d'extraction peut être adaptée selon la durée des vidéos et les besoins de l'analyse.

## 5.5 Qwen et YOLO

Il est important de distinguer deux approches.

| Fonction | Qwen multimodal | YOLO |
|---|---|---|
| Décrire une image | Oui | Non |
| Répondre à une question | Oui | Non |
| Détecter des objets | Selon le modèle | Oui |
| Localiser des objets | Selon le modèle | Oui |
| Identifier une espèce | Selon les capacités du modèle | Avec un modèle adapté |

Ces deux technologies peuvent être complémentaires.

Un détecteur spécialisé pourrait repérer les oiseaux, puis un modèle multimodal pourrait analyser les images sélectionnées.

Cette approche constitue une piste d'évolution.

## 5.6 Les faux positifs

<p align="center">
  <img src="./Images/faux_positif.jpg" alt="Exemple de faux positif" width="85%">
</p>

Une caméra utilisant un détecteur de mouvement peut déclencher un enregistrement sans qu'un oiseau soit réellement présent.

Plusieurs éléments peuvent provoquer ce phénomène :

- Le mouvement des feuilles.
- Les variations de luminosité.
- Les changements d'ombres.
- Les mouvements d'autres éléments de l'environnement.
- Les variations météorologiques.

C'est ce que l'on appelle un faux positif.

Notre objectif est d'étudier ces situations et de limiter les analyses inutiles.

L'intelligence artificielle peut apporter une seconde étape de vérification, mais elle peut également se tromper.

Elle doit donc être considérée comme un outil d'aide à l'analyse.

<p align="center">
  <img src="./Images/qwen_analyse_oiseau.jpg" alt="Analyse visuelle d'un oiseau avec Qwen" width="85%">
</p>

---

# 6. SAILU Converter V4

<p align="center">
  <img src="./Images/app_converter_sailu_image.jpg" alt="Interface de SAILU Converter V4" width="85%">
</p>

## 6.1 Présentation

SAILU Converter V4 est un logiciel développé dans le cadre du projet Uncaged.

Il permet de parcourir une carte microSD ou un dossier local afin de retrouver les enregistrements propriétaires `.media` et de les convertir automatiquement en fichiers MP4.

L'objectif est de simplifier le traitement de grandes quantités de vidéos sans devoir convertir manuellement chaque fichier.

## 6.2 Fonctionnalités

- Sélection d'un dossier source.
- Recherche récursive des fichiers `.media`.
- Détection des enregistrements présents dans les sous-dossiers.
- Conversion automatisée par lots.
- Suivi de la progression.
- Journalisation des opérations.
- Comptabilisation des réussites et des erreurs.
- Conservation des fichiers originaux.
- Suivi des conversions déjà réalisées.

## 6.3 Tutoriel d'utilisation

### Étape 1 — Sélectionner le dossier source

Lancez SAILU Converter V4.

Dans la section Carte SD / Dossier source, cliquez sur :

`CHOISIR LA RACINE`

Sélectionnez ensuite la racine de votre carte microSD ou le dossier contenant les enregistrements.

<p align="center">
  <img src="./Images/tuto_app_01.jpg" alt="Interface principale" width="85%">
</p>

<p align="center">
  <img src="./Images/tuto_app_02.jpg" alt="Sélection du dossier source" width="85%">
</p>

### Étape 2 — Scanner les fichiers

Cliquez sur :

`SCANNER TOUT LE DOSSIER`

Le logiciel parcourt les dossiers et sous-dossiers à la recherche des fichiers `.media`.

<p align="center">
  <img src="./Images/tuto_app_03.png" alt="Scan des fichiers MEDIA" width="85%">
</p>

### Étape 3 — Lancer les conversions

Cliquez sur :

`CONVERTIR TOUT`

Le logiciel démarre le traitement des fichiers détectés.

<p align="center">
  <img src="./Images/tuto_app_04.jpg" alt="Lancement de la conversion" width="85%">
</p>

<p align="center">
  <img src="./Images/tuto_app_04.png" alt="Progression des conversions" width="85%">
</p>

### Étape 4 — Consulter le résultat

À la fin du traitement, une fenêtre récapitulative indique le bilan des opérations :

- Réussies.
- Erreurs.
- Ignorées.

<p align="center">
  <img src="./Images/tuto_app_05.jpg" alt="Bilan des conversions" width="85%">
</p>

### Étape 5 — Récupérer les vidéos

Le dossier `MP4` est créé dans le répertoire source.

<p align="center">
  <img src="./Images/tuto_app_06.jpg" alt="Dossier MP4 généré" width="85%">
</p>

<p align="center">
  <img src="./Images/tuto_app_final.jpg" alt="Résultat final de la conversion" width="85%">
</p>

Les fichiers originaux `.media` et `.info` sont conservés afin de ne pas perdre les données enregistrées par la caméra.

Un fichier d'état :

`.sailu_state.json`

permet également de conserver des informations sur les conversions déjà réalisées.

---

# 7. Analyse des fichiers vidéo

## 7.1 Le problème des fichiers .media

L'une des premières difficultés rencontrées concerne le format des vidéos enregistrées par la caméra.

Au lieu de produire directement des fichiers MP4 classiques, la caméra stocke ses enregistrements dans des fichiers portant l'extension :

`.media`

Cette extension ne correspond pas à un format vidéo standard directement exploitable par la plupart des lecteurs multimédias.

<p align="center">
  <img src="./Images/exemple_fichiers_media_bruts.jpg" alt="Exemple de fichiers MEDIA originaux" width="85%">
</p>

## 7.2 Analyse des données

La première étape consiste à examiner le contenu des fichiers, notamment leur en-tête binaire.

Pour cela, plusieurs outils peuvent être utilisés :

- Éditeurs hexadécimaux.
- Format-Hex sous Windows.
- FFprobe.
- FFmpeg.
- Scripts Python.

Cette analyse a permis d'identifier un flux vidéo utilisant le codec H.265 / HEVC.

## 7.3 H.265 / HEVC

HEVC signifie High Efficiency Video Coding.

Il s'agit d'un codec de compression vidéo permettant de conserver une bonne qualité d'image tout en réduisant la taille des fichiers.

Dans notre cas, l'identification du flux HEVC a permis d'envisager une récupération des vidéos sans utiliser l'application mobile du fabricant.

## 7.4 De .media vers .mp4

Le traitement consiste à :

1. Lire le fichier original.
2. Identifier et gérer son en-tête éventuel.
3. Récupérer le flux vidéo HEVC.
4. Interpréter les données avec FFmpeg.
5. Générer un fichier MP4 exploitable.

Exemple d'analyse :

```bash
ffprobe -v error \
  -show_streams \
  -show_format \
  fichier.mp4
```

<p align="center">
  <img src="./Images/image_pc_erreur.jpg" alt="Exemple de difficulté rencontrée pendant l'analyse vidéo" width="85%">
</p>

<p align="center">
  <img src="./Images/video-inaccessible.jpg" alt="Exemple de vidéo inaccessible" width="85%">
</p>

---

# 8. Étude du matériel

## 8.1 Sanilu BF002

Le matériel principal de notre étude est une caméra d'observation des oiseaux Sanilu BF002, commercialisée avec l'application mobile Bird Lover.

Cette caméra permet d'observer son environnement et d'enregistrer des séquences vidéo lors de certaines détections.

Elle constitue le point de départ de notre travail d'ingénierie inversée.

## 8.2 Caractéristiques annoncées

| Caractéristique | Valeur |
|---|---|
| Modèle | Sanilu BF002 |
| Résolution annoncée | Full HD 1920 × 1080 |
| Capteur annoncé | 2 mégapixels |
| Champ de vision annoncé | 130° |
| Vision nocturne | 6 LED infrarouges |
| Détection de mouvement | PIR |
| Connectivité | Wi-Fi 2,4 GHz |
| Stockage | Carte microSD |
| Batterie annoncée | Lithium-ion 5 200 mAh |
| Alimentation | 5 V / 2 A |
| Connectique | USB-C |
| Recharge solaire | Compatible |

Ces caractéristiques proviennent des informations disponibles sur le produit et ne constituent pas toutes des mesures réalisées directement sur notre exemplaire.

## 8.3 Pourquoi étudier cette caméra ?

Notre objectif est de dépasser les limites imposées par l'écosystème logiciel d'origine.

Nous cherchons notamment à comprendre :

- Comment les enregistrements sont créés.
- Comment les fichiers sont organisés sur la carte SD.
- Quel codec vidéo est utilisé.
- Comment le matériel communique avec son environnement.
- Quels composants électroniques sont présents.
- Comment le système embarqué est organisé.

<p align="center">
  <img src="./Images/carte_mere.jpg" alt="Carte électronique de la caméra" width="85%">
</p>

<p align="center">
  <img src="./Images/carte_mere_01.jpeg" alt="Première face de la carte mère" width="85%">
</p>

<p align="center">
  <img src="./Images/carte_mere_02.jpeg" alt="Seconde face de la carte mère" width="85%">
</p>

Le circuit imprimé présente notamment le marquage :

`NX-202207-V1.0.7`

---

# 9. Architecture électronique

L'étude de la carte mère permet d'identifier plusieurs zones fonctionnelles.

## 9.1 Connectique et alimentation

Les marquages observés comprennent notamment :

| Marquage | Fonction supposée |
|---|---|
| BAT | Connexion de la batterie |
| WIFI_3V3 | Alimentation du circuit Wi-Fi |
| CPU_3V3 | Rail d'alimentation du processeur |
| CPU_VCC | Alimentation du processeur |
| PIR_3V3 | Alimentation du détecteur PIR |
| SPK | Connexion du haut-parleur |
| MIC | Connexion du microphone |

Ces identifications sont basées sur les marquages présents sur la carte et restent à confirmer électriquement lorsque nécessaire.

## 9.2 Processeur et stockage

| Élément | Identification |
|---|---|
| SoC | Ingenic T31, famille à confirmer |
| Mémoire Flash | GigaDevice GD25Q127C détectée |
| Capacité mémoire | 128 Mbits / 16 Mo |
| Lecteur | MicroSD |
| Connectique | Connecteurs et points de test |

## 9.3 Le SoC Ingenic

L'Ingenic T31 est une famille de systèmes sur puce destinée notamment aux applications de vidéo embarquée.

L'identification de ce composant est importante pour comprendre :

- L'architecture du système.
- Les possibilités de traitement vidéo.
- Les ressources matérielles disponibles.
- Le fonctionnement du firmware.
- Les possibilités d'analyse logicielle.

L'identification exacte du SoC de notre exemplaire doit être confirmée par ses références physiques.

## 9.4 Le module Wi-Fi

La zone du module Wi-Fi a été repérée sur la carte.

Cette observation est importante pour étudier la compatibilité éventuelle avec un firmware alternatif.

La piste du module Airoha ATBM603x est étudiée dans le cadre de la configuration OpenIPC.

## 9.5 Outillage électronique

Pour documenter et étudier les composants, nous disposons notamment de différents adaptateurs et accessoires de test.

| Matériel | Fonction |
|---|---|
| Pince SOIC8 / SOP8 | Interface de test pour mémoire |
| Support SOP16 | Support de composants |
| Adaptateur ZIF | Adaptation et maintien de composants |
| Adaptateur PCB 2×4 broches | Interface de connexion |

<p align="center">
  <img src="./Images/pince.jpeg" alt="Pince de test électronique" width="45%">
  <img src="./Images/adap_support.jpeg" alt="Support de composant" width="45%">
</p>

<p align="center">
  <img src="./Images/adap_bcb_4_broche.jpeg" alt="Adaptateur PCB quatre broches" width="45%">
  <img src="./Images/support_teste.jpeg" alt="Support de test électronique" width="45%">
</p>

---

# 10. Analyse du système embarqué

Une caméra connectée ne se limite pas à son circuit électronique.

Elle embarque également un environnement logiciel permettant de gérer les différents composants.

Cet environnement peut être constitué de plusieurs couches :

```text
         CAMÉRA CONNECTÉE
                 |
                 v
          APPLICATIONS
                 |
                 v
          SYSTÈME EMBARQUÉ
                 |
                 v
              FIRMWARE
                 |
          +------+------+
          |             |
          v             v
       PILOTES       SERVICES
          |             |
          +------+------+
                 |
                 v
           MATÉRIEL / SoC
```

## 10.1 Ce que nous cherchons à comprendre

Notre travail porte notamment sur :

- L'organisation du firmware.
- Les informations de version.
- L'environnement logiciel embarqué.
- Les composants système.
- Les services de communication.
- La gestion du stockage.
- Les éventuelles dépendances aux services du fabricant.

L'utilisation d'un système Linux embarqué est une hypothèse de travail qui doit être confirmée par l'analyse du firmware.

## 10.2 Solutions alternatives étudiées

Nous nous intéressons à plusieurs projets permettant de mieux comprendre les systèmes de caméras IP.

| Projet | Description |
|---|---|
| OpenIPC | Projet de firmware ouvert pour certaines caméras IP |
| Thingino | Projet de firmware alternatif pour certains matériels embarqués |

Ces projets constituent des pistes d'étude.

Leur compatibilité avec la Sanilu BF002 doit être vérifiée.

Les expérimentations de reprogrammation sont documentées dans le dernier chapitre.

---

# 11. Technologies utilisées

Uncaged utilise plusieurs outils issus de domaines différents.

## Développement et automatisation

| Technologie | Utilisation |
|---|---|
| Python | Automatisation et développement d'outils |
| JSON | Organisation et stockage de données |
| Scripts | Traitement automatisé des fichiers |

## Traitement multimédia

| Technologie | Utilisation |
|---|---|
| FFmpeg | Conversion et manipulation vidéo |
| FFprobe | Analyse des caractéristiques multimédias |
| H.265 / HEVC | Codec vidéo identifié |
| MP4 | Format de sortie standard |

## Intelligence artificielle

| Technologie | Utilisation |
|---|---|
| Qwen | Analyse et interprétation visuelle selon la variante utilisée |
| Vision multimodale | Compréhension des images |
| Prompt engineering | Définition des consignes d'analyse |
| YOLO | Piste complémentaire pour la détection spécialisée |

## Électronique et analyse

| Outil / composant | Utilisation |
|---|---|
| CH341A | Programmateur USB utilisé pendant les expérimentations |
| NeoProgrammer | Lecture et écriture de mémoire |
| GD25Q127C | Mémoire Flash identifiée |
| Éditeur hexadécimal | Analyse des données binaires |
| Adaptateurs électroniques | Connexion et test des composants |

---

# 12. Difficultés et enseignements

Un projet de recherche ne se déroule pas toujours comme prévu.

Plusieurs difficultés ont été rencontrées au cours des expérimentations.

| Difficulté | Travail réalisé |
|---|---|
| Fichiers .media illisibles | Analyse de leur structure et identification du flux vidéo |
| Conversion vidéo complexe | Développement de SAILU Converter |
| Grande quantité de données | Automatisation du traitement |
| Erreurs FFmpeg | Analyse des paramètres et des flux |
| Déclenchements inutiles | Étude des faux positifs |
| Identification des composants | Observation et documentation de la carte |
| Firmware propriétaire | Recherche et analyse de l'environnement embarqué |
| Identification de la mémoire | Comparaison des références et du SPI ID |
| Première vérification incorrecte | Nouvelle tentative et comparaison réussie |

## Ce que nous avons appris

Ces expérimentations nous ont permis de mieux comprendre plusieurs domaines :

- La structure des fichiers et des flux multimédias.
- Le fonctionnement des codecs vidéo.
- L'automatisation de tâches complexes.
- Les possibilités et les limites des modèles multimodaux.
- Les difficultés liées à la reconnaissance visuelle.
- L'organisation d'un système électronique embarqué.
- Les contraintes liées aux mémoires Flash.
- La nécessité de vérifier les résultats après chaque opération.

---

# 13. Perspectives

Uncaged est un projet évolutif.

Certaines fonctionnalités sont déjà expérimentées, tandis que d'autres nécessitent encore des recherches et des validations.

## Travaux réalisés et expérimentés

- Étude de la caméra Sanilu BF002.
- Observation et classement des fichiers `.media`.
- Identification du codec H.265 / HEVC.
- Premiers essais de récupération vidéo.
- Développement de SAILU Converter V4.
- Automatisation de la conversion par lots.
- Expérimentations d'analyse visuelle avec Qwen.
- Étude des faux positifs.
- Documentation photographique de la carte électronique.
- Sauvegarde du firmware d'origine.
- Expérimentations d'écriture et de vérification d'une image OpenIPC.

## Recherches à approfondir

- Identification définitive des composants électroniques.
- Confirmation du SoC et de son architecture.
- Analyse approfondie du firmware.
- Validation fonctionnelle du démarrage OpenIPC.
- Étude des communications réseau.
- Validation de la compatibilité du Wi-Fi.
- Amélioration de la chaîne de reconnaissance des oiseaux.
- Évaluation de la fiabilité des identifications.
- Structuration d'une base de données d'observations.

## Notre vision

À terme, nous souhaitons construire un environnement permettant de :

- Récupérer automatiquement les enregistrements.
- Convertir les vidéos sans dépendre de l'application propriétaire.
- Analyser les images avec une intelligence artificielle locale.
- Identifier les oiseaux avec une fiabilité mesurable.
- Conserver et exploiter les observations.
- Maîtriser autant que possible le fonctionnement du matériel.

---

# 14. Équipe

Uncaged est développé dans le cadre du projet PIAF au lycée Louis de Cormontaigne de Metz.

### Matthieu Farcot

**Développeur senior et responsable du projet**

### Moadh Kamel

**Développeur junior — Élève de première Bac Pro CIEL**

Participation au développement des outils, à l'analyse technique, à l'expérimentation, à l'automatisation et à la documentation du projet.

---

# 15. Documentation et licence

## Licence

Ce projet est distribué sous licence :

**GNU Affero General Public License v3.0 — AGPL-3.0-only**

Cette licence permet notamment de consulter, modifier et redistribuer le code dans les conditions définies par la licence.

Elle impose également des obligations spécifiques lorsque le logiciel est utilisé à travers un réseau.

Retrouvez le texte complet :

[GNU Affero General Public License v3.0](https://www.gnu.org/licenses/agpl-3.0.html)

## Informations du projet

| Information | Détail |
|---|---|
| Nom | Uncaged |
| Projet associé | PIAF |
| Établissement | Lycée Louis de Cormontaigne — Metz |
| Année | 2026 |
| Domaine | Intelligence artificielle et ingénierie inversée |
| Langage principal | Python |
| Traitement vidéo | FFmpeg |
| IA | Qwen |
| Firmware alternatif étudié | OpenIPC |
| Licence | AGPL-3.0-only |
| Identifiant SPDX | AGPL-3.0-only |

## Remerciements

Nous remercions les personnes qui rendent possible le projet PIAF et les initiatives pédagogiques permettant aux élèves de travailler sur des problématiques techniques réelles.

Nous remercions également les communautés open source qui partagent leurs connaissances, leurs outils et leurs recherches.

---

# 16. Reprogrammation de la caméra : du firmware propriétaire à OpenIPC

<p align="center">
  <img src="./Images/jour2_01_carte_mere_recto_verso.jpg" alt="Carte mère de la caméra Sanilu BF002" width="85%">
</p>

### Lecture de la mémoire Flash · Sauvegarde du firmware · Écriture d'OpenIPC · Vérification

Cette dernière partie documente les sessions de reprogrammation de la caméra Sanilu BF002, menées dans le cadre du projet Uncaged / PIAF.

Après l'étude des fichiers vidéo, le développement de SAILU Converter et l'analyse de la carte électronique, nous avons voulu aller plus loin : étudier directement la mémoire contenant le firmware de la caméra.

L'objectif était de sauvegarder le firmware propriétaire, d'étudier les possibilités d'un firmware alternatif et d'expérimenter OpenIPC.

> **Objectif :** comprendre le fonctionnement du firmware d'origine et étudier la possibilité de remplacer l'environnement logiciel propriétaire par une solution alternative.

<p align="center">
  <a href="https://openipc.org/">
    <img src="https://img.shields.io/badge/Firmware-OpenIPC-00ADD8?logo=openipc&logoColor=white" alt="OpenIPC">
  </a>
  <img src="https://img.shields.io/badge/Logiciel-NeoProgrammer%202.2.0.10-2E86AB" alt="NeoProgrammer">
  <img src="https://img.shields.io/badge/Programmeur-CH341A-orange" alt="CH341A">
  <img src="https://img.shields.io/badge/Mémoire-GigaDevice%2016Mo-FFC107" alt="GigaDevice">
  <img src="https://img.shields.io/badge/SoC-Ingenic%20T31%20family-8B5CF6" alt="Ingenic">
</p>

## 16.1 Matériel et logiciels utilisés

| Équipement | Rôle |
|---|---|
| Caméra Sanilu BF002 | Matériel cible |
| Carte mère NX-202207-V1.0.7 | Circuit électronique étudié |
| Programmeur CH341A | Interface USB de programmation SPI |
| Pince de test SOIC8 | Interface de connexion |
| PC Windows | Poste de travail |
| NeoProgrammer 2.2.0.10 | Logiciel de lecture, écriture et vérification |
| OpenIPC | Firmware alternatif étudié |

### Vérification du programmeur

Avant les opérations, le programmeur est observé dans le Gestionnaire de périphériques Windows.

<p align="center">
  <img src="./Images/jour1_08_gestionnaire_peripheriques.jpg" alt="Gestionnaire de périphériques" width="85%">
</p>

<p align="center">
  <img src="./Images/jour1_09_gestionnaire_peripheriques_interface.jpg" alt="Interface du gestionnaire de périphériques" width="85%">
</p>

<p align="center">
  <img src="./Images/jour1_10_gestionnaire_peripheriques_perifs.jpg" alt="Périphériques détectés" width="85%">
</p>

<p align="center">
  <img src="./Images/jour1_13_gestionnaire_peripheriques.jpg" alt="Vue complète du gestionnaire de périphériques" width="85%">
</p>

## 16.2 Identification de la mémoire Flash

La mémoire Flash est un composant essentiel de la caméra.

Elle conserve notamment les données du firmware et les éléments nécessaires au fonctionnement du système embarqué.

Lors de nos recherches, NeoProgrammer a identifié une mémoire de la famille GigaDevice GD25Q128.

### Caractéristiques relevées

| Paramètre | Valeur |
|---|---|
| Référence détectée | GD25Q127C [3.3V] |
| Fabricant | GigaDevice |
| SPI ID relevé | `C84018` |
| Famille | GD25Q128 |
| Type | SPI NOR |
| Capacité | 128 Mbits |
| Taille | 16 Mo |
| Taille en octets | 16 777 216 |
| Tension logique | 3,3 V |

La référence détectée et le SPI ID ont servi à sélectionner la famille de mémoire correspondante dans NeoProgrammer.

<p align="center">
  <img src="./Images/jour2_14_identification_gd25q127c.jpg" alt="Identification de la mémoire GD25Q127C" width="85%">
</p>

### Recherche de la référence

<p align="center">
  <img src="./Images/jour1_03_identification_puce_spi_id_C84018.jpg" alt="Identification du SPI ID" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_11_recherche_puce_spi.jpg" alt="Recherche de la mémoire SPI" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_12_recherche_puce_spi_2.jpg" alt="Résultats de recherche SPI" width="85%">
</p>

Une piste de recherche I²C a également été étudiée avant de retenir la mémoire SPI NOR.

<p align="center">
  <img src="./Images/jour2_09_recherche_puce_i2c.jpg" alt="Recherche d'une référence I2C" width="85%">
</p>

## 16.3 Jour 1 — 10 décembre : sauvegarde et premières expérimentations

La première journée a principalement été consacrée à l'identification de la mémoire, à la lecture du firmware d'origine et à l'étude des premières images OpenIPC.

### Lecture du firmware d'origine

**14:17:02 — Lecture complète : succès.**

Une lecture complète de la mémoire principale a été réalisée.

| Mesure | Valeur |
|---|---|
| Taille lue | 16 777 216 octets |
| Durée | 00:02:19.736 |
| CRC32 du dump d'origine | `0x04735A77` |
| Résultat | Succès |

Ce dump constitue la sauvegarde de référence du firmware propriétaire.

Il est important de le conserver afin de disposer d'une référence pour les analyses et les éventuelles opérations de restauration.

<p align="center">
  <img src="./Images/jour1_02_lecture_firmware_origine_succes.jpg" alt="Lecture du firmware d'origine réussie" width="85%">
</p>

### Observation du buffer

<p align="center">
  <img src="./Images/jour1_01_neoprogrammer_buffer.jpg" alt="Buffer mémoire du firmware d'origine" width="85%">
</p>

<p align="center">
  <img src="./Images/jour1_11_neoprogrammer_buffer.jpg" alt="Buffer mémoire — détail" width="85%">
</p>

<p align="center">
  <img src="./Images/jour1_12_neoprogrammer_buffer.jpg" alt="Buffer mémoire — deuxième détail" width="85%">
</p>

### Première configuration OpenIPC

Une première configuration a été étudiée pour une cible Ingenic T31A avec une mémoire NOR de 8 Mo.

| Paramètre | Valeur |
|---|---|
| Cible | Ingenic T31A |
| Mémoire configurée | NOR 8 Mo |
| Layout | 8MB / 5MB rootfs |
| Version | Lite |
| Image étudiée | `openipc-t31a-nor-lite-8mb.bin` |

Cette première configuration a permis d'explorer les possibilités offertes par le générateur de guide OpenIPC.

<p align="center">
  <img src="./Images/jour1_06_openipc_installation_guide_t31a.jpg" alt="Guide d'installation OpenIPC T31A" width="85%">
</p>

<p align="center">
  <img src="./Images/jour1_07_openipc_flash_bootloader_shell.jpg" alt="Documentation OpenIPC relative au flashage" width="85%">
</p>

### Première écriture expérimentale

**14:33:53 — Première écriture : succès indiqué par NeoProgrammer.**

| Mesure | Valeur |
|---|---|
| Image | `openipc-t31a-nor-lite-8mb.bin` |
| Taille | 8 388 608 octets |
| CRC32 de l'image | `0xD9063527` |
| Durée | 00:01:28.042 |

<p align="center">
  <img src="./Images/jour1_04_ecriture_openipc_t31a_lite_8mb.jpg" alt="Première expérimentation OpenIPC T31A" width="85%">
</p>

<p align="center">
  <img src="./Images/jour1_05_ecriture_succes_verification.jpg" alt="Résultat de la première écriture" width="85%">
</p>

Cette première expérimentation a ensuite conduit à poursuivre l'identification du matériel et à revoir la configuration de la cible.

## 16.4 Jour 2 — 11 décembre : identification et nouvelle configuration

La deuxième journée a été consacrée à l'étude plus approfondie de la carte électronique, à l'identification de la mémoire et à la préparation d'une nouvelle configuration.

### Observation de la carte

<p align="center">
  <img src="./Images/jour2_01_carte_mere_recto_verso.jpg" alt="Carte mère recto verso" width="85%">
</p>

La zone du module Wi-Fi a également été repérée.

<p align="center">
  <img src="./Images/jour2_06_zone_module_wifi.jpg" alt="Zone du module Wi-Fi" width="85%">
</p>

Cette observation a permis d'orienter les recherches de compatibilité vers la piste Airoha ATBM603x.

Cette compatibilité reste à confirmer par un test fonctionnel.

### Configuration OpenIPC T31X

La configuration étudiée a ensuite évolué vers une cible T31X avec une mémoire NOR de 16 Mo.

| Paramètre | Valeur |
|---|---|
| Image étudiée | `openipc-t31x-atbm603x-A.bin` |
| Taille | 16 777 216 octets |
| Cible | Ingenic T31X |
| Mémoire | NOR 16 Mo |
| Layout | 16MB / 10MB rootfs |
| Version | Ultimate |
| Module Wi-Fi visé | Airoha ATBM603x |

<p align="center">
  <img src="./Images/jour2_05_openipc_configuration_t31x_ultimate.jpg" alt="Configuration OpenIPC T31X Ultimate" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_03_openipc_choix_rootfs.jpg" alt="Choix du layout rootfs" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_04_openipc_choix_source_fichiers.jpg" alt="Choix de la source des fichiers" width="85%">
</p>

La communauté OpenIPC a également été consultée pour approfondir les recherches.

<p align="center">
  <img src="./Images/jour2_02_openipc_communaute.jpg" alt="Communauté OpenIPC" width="85%">
</p>

## 16.5 Difficultés rencontrées pendant la session

Plusieurs problèmes ont été observés pendant les expérimentations.

| Difficulté | Observation |
|---|---|
| Détection 24C01 | Mauvaise sélection de famille de mémoire |
| `Buffer size not equal to IC size` | Taille du buffer incompatible avec la référence sélectionnée |
| `La puce ne répond pas` | Communication instable avec la mémoire |
| Lecture en `FF FF` | Données non exploitables lors de l'essai |
| Erreur de comparaison à `0x09` | Première vérification non concluante |

### Erreur de détection 24C01

<p align="center">
  <img src="./Images/jour2_07_erreur_detection_24c01.jpg" alt="Erreur de détection 24C01" width="85%">
</p>

### Erreur de communication avec la mémoire

<p align="center">
  <img src="./Images/jour2_15_erreur_puce_ne_repond_pas.jpg" alt="La puce ne répond pas" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_19_memoire_effacee_deconnexion.jpg" alt="Observation d'une mémoire non lue et d'une déconnexion" width="85%">
</p>

### Différentes observations du buffer

<p align="center">
  <img src="./Images/jour2_08_neoprogrammer_buffer.jpg" alt="Buffer NeoProgrammer" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_10_neoprogrammer_buffer.jpg" alt="Buffer NeoProgrammer — deuxième observation" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_13_neoprogrammer_buffer.jpg" alt="Buffer NeoProgrammer — troisième observation" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_16_neoprogrammer_buffer.jpg" alt="Buffer NeoProgrammer — quatrième observation" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_17_neoprogrammer_buffer.jpg" alt="Buffer NeoProgrammer — cinquième observation" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_18_neoprogrammer_buffer.jpg" alt="Buffer NeoProgrammer — sixième observation" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_20_neoprogrammer_buffer.jpg" alt="Buffer NeoProgrammer — septième observation" width="85%">
</p>

Ces difficultés ont montré l'importance de l'identification correcte de la mémoire et de la fiabilité des résultats obtenus.

## 16.6 Écriture de l'image OpenIPC T31X

Après les recherches et les essais précédents, une nouvelle image a été préparée pour la configuration T31X.

**09:45:47 — Écriture de l'image : succès indiqué par NeoProgrammer.**

| Mesure | Valeur |
|---|---|
| Image | `openipc-t31x-atbm603x-A.bin` |
| Taille | 16 777 216 octets |
| CRC32 de l'image | `0xAF2B69BD` |
| Durée d'écriture | 00:02:01.204 |
| Résultat | Succès indiqué par le logiciel |

<p align="center">
  <img src="./Images/jour2_21_ecriture_t31x_crc32.jpg" alt="Écriture T31X et CRC32" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_22_ecriture_t31x_succes.jpg" alt="Écriture T31X réussie" width="85%">
</p>

## 16.7 Vérification de l'écriture

La vérification est une étape essentielle.

Un message indiquant que l'écriture est terminée ne suffit pas à confirmer que les données présentes dans la mémoire correspondent exactement à l'image attendue.

Il faut également comparer les données.

### Première vérification

**09:49:28 — Première comparaison : échec.**

Une erreur de comparaison a été signalée à l'adresse :

`0x00000009`

| Élément | Valeur |
|---|---|
| Adresse | `0x00000009` |
| Device | `0x00` |
| Buffer | `0x43` |
| Résultat | Échec de comparaison |

<p align="center">
  <img src="./Images/jour2_23_erreur_verification_0x09.jpg" alt="Première erreur de vérification à l'offset 0x09" width="85%">
</p>

Cette première vérification n'était donc pas concluante.

### Nouvelle tentative

Une nouvelle tentative a ensuite été réalisée.

<p align="center">
  <img src="./Images/jour2_24_reessai_verification.jpg" alt="Nouvelle tentative de vérification" width="85%">
</p>

### Vérification finale

**Vers 10:00 — Vérification finale : succès.**

| Mesure | Valeur |
|---|---|
| Durée | 00:02:19.575 |
| Résultat | Succès |
| Correspondance | Vérification réussie |

<p align="center">
  <img src="./Images/jour2_25_verification_en_cours.jpg" alt="Vérification finale en cours" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_26_verification_succes.jpg" alt="Vérification finale réussie" width="85%">
</p>

> **Résultat :** la comparaison finale réalisée par NeoProgrammer a été indiquée comme réussie.
>
> Cela valide la correspondance des données lors de la vérification.
>
> **Cela ne prouve pas encore que la caméra démarre correctement avec ce firmware.** Le démarrage, le réseau, le Wi-Fi et le fonctionnement vidéo restent à tester et à documenter.

## 16.8 Récapitulatif des opérations

| Date | Opération | Résultat | Détail |
|---|---|---|---|
| 10/12 | Lecture du firmware d'origine | Succès | CRC32 `0x04735A77` |
| 10/12 | Première écriture T31A 8 Mo | Succès indiqué | CRC32 `0xD9063527` |
| 11/12 | Identification de la mémoire | Référence identifiée | GD25Q127C / famille GD25Q128 |
| 11/12 | Écriture OpenIPC T31X 16 Mo | Succès indiqué | CRC32 `0xAF2B69BD` |
| 11/12 | Première vérification | Échec | Écart à `0x09` |
| 11/12 | Nouvelle tentative | Succès | Vérification finale réussie |

### Bilan

- Le firmware propriétaire d'origine a été lu et sauvegardé.
- La mémoire Flash a été identifiée comme appartenant à la famille GigaDevice GD25Q128.
- Plusieurs configurations OpenIPC ont été étudiées.
- Une image T31X de 16 Mo a été écrite.
- Une première comparaison a échoué.
- Une nouvelle vérification a ensuite été indiquée comme réussie.

## 16.9 Étapes suivantes

La vérification mémoire constitue une étape importante, mais le travail n'est pas terminé.

Les prochaines étapes sont :

- [ ] Vérifier le démarrage de la caméra.
- [ ] Observer les messages de démarrage si une interface de diagnostic est disponible.
- [ ] Vérifier la détection réseau.
- [ ] Vérifier l'accès à l'interface OpenIPC.
- [ ] Tester le fonctionnement du capteur vidéo.
- [ ] Étudier la compatibilité du module Wi-Fi.
- [ ] Vérifier les flux vidéo.
- [ ] Documenter les résultats fonctionnels.
- [ ] Conserver plusieurs copies du dump d'origine.

Ces étapes permettront de déterminer si l'image écrite est réellement compatible avec le matériel.

## 16.10 Galerie des expérimentations

Cette galerie rassemble les photographies des deux journées de travail.

Les images documentent les observations, les essais, les erreurs rencontrées et les résultats obtenus.

### Jour 1 — 10 décembre 2026

<p align="center">
  <img src="./Images/jour1_01_neoprogrammer_buffer.jpg" alt="Préparation du buffer" width="85%">
</p>

<p align="center">
  <img src="./Images/jour1_02_lecture_firmware_origine_succes.jpg" alt="Lecture du firmware original" width="85%">
</p>

<p align="center">
  <img src="./Images/jour1_03_identification_puce_spi_id_C84018.jpg" alt="Identification SPI ID" width="85%">
</p>

<p align="center">
  <img src="./Images/jour1_04_ecriture_openipc_t31a_lite_8mb.jpg" alt="Première écriture OpenIPC" width="85%">
</p>

<p align="center">
  <img src="./Images/jour1_05_ecriture_succes_verification.jpg" alt="Résultat de la première écriture" width="85%">
</p>

<p align="center">
  <img src="./Images/jour1_06_openipc_installation_guide_t31a.jpg" alt="Guide OpenIPC" width="85%">
</p>

<p align="center">
  <img src="./Images/jour1_07_openipc_flash_bootloader_shell.jpg" alt="Documentation OpenIPC" width="85%">
</p>

<p align="center">
  <img src="./Images/jour1_08_gestionnaire_peripheriques.jpg" alt="Gestionnaire de périphériques" width="85%">
</p>

<p align="center">
  <img src="./Images/jour1_09_gestionnaire_peripheriques_interface.jpg" alt="Interface du gestionnaire" width="85%">
</p>

<p align="center">
  <img src="./Images/jour1_10_gestionnaire_peripheriques_perifs.jpg" alt="Périphériques" width="85%">
</p>

<p align="center">
  <img src="./Images/jour1_11_neoprogrammer_buffer.jpg" alt="Buffer NeoProgrammer" width="85%">
</p>

<p align="center">
  <img src="./Images/jour1_12_neoprogrammer_buffer.jpg" alt="Buffer NeoProgrammer — détail" width="85%">
</p>

<p align="center">
  <img src="./Images/jour1_13_gestionnaire_peripheriques.jpg" alt="Gestionnaire de périphériques" width="85%">
</p>

### Jour 2 — 11 décembre 2026

<p align="center">
  <img src="./Images/jour2_01_carte_mere_recto_verso.jpg" alt="Carte mère recto verso" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_02_openipc_communaute.jpg" alt="Communauté OpenIPC" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_03_openipc_choix_rootfs.jpg" alt="Choix rootfs" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_04_openipc_choix_source_fichiers.jpg" alt="Choix des fichiers source" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_05_openipc_configuration_t31x_ultimate.jpg" alt="Configuration T31X Ultimate" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_06_zone_module_wifi.jpg" alt="Zone du module Wi-Fi" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_07_erreur_detection_24c01.jpg" alt="Erreur de détection 24C01" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_08_neoprogrammer_buffer.jpg" alt="Buffer NeoProgrammer" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_09_recherche_puce_i2c.jpg" alt="Recherche I2C" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_10_neoprogrammer_buffer.jpg" alt="Buffer NeoProgrammer" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_11_recherche_puce_spi.jpg" alt="Recherche SPI" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_12_recherche_puce_spi_2.jpg" alt="Recherche SPI — deuxième vue" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_13_neoprogrammer_buffer.jpg" alt="Buffer NeoProgrammer" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_14_identification_gd25q127c.jpg" alt="Identification GD25Q127C" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_15_erreur_puce_ne_repond_pas.jpg" alt="Erreur de communication avec la puce" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_16_neoprogrammer_buffer.jpg" alt="Buffer NeoProgrammer" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_17_neoprogrammer_buffer.jpg" alt="Buffer NeoProgrammer" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_18_neoprogrammer_buffer.jpg" alt="Buffer NeoProgrammer" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_19_memoire_effacee_deconnexion.jpg" alt="Observation de la mémoire et déconnexion" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_20_neoprogrammer_buffer.jpg" alt="Buffer NeoProgrammer" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_21_ecriture_t31x_crc32.jpg" alt="Écriture T31X et CRC32" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_22_ecriture_t31x_succes.jpg" alt="Écriture T31X réussie" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_23_erreur_verification_0x09.jpg" alt="Erreur de vérification à l'adresse 0x09" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_24_reessai_verification.jpg" alt="Nouvelle tentative de vérification" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_25_verification_en_cours.jpg" alt="Vérification en cours" width="85%">
</p>

<p align="center">
  <img src="./Images/jour2_26_verification_succes.jpg" alt="Vérification finale réussie" width="85%">
</p>

---

<p align="center">
  <img src="./Images/uncaged.jpg" alt="Logo Uncaged" width="320">
</p>

<p align="center">
  <strong>UNCAGED — PIAF</strong><br>
  Lycée Louis de Cormontaigne · Metz
</p>

<p align="center">
  <strong>Notre matériel. Notre code. Notre liberté.</strong><br>
  Comprendre la technologie, ne plus la subir.
</p>

<p align="center">
  <sub>Made with curiosity, code and a little bit of hacking.</sub>
</p>
