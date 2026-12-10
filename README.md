# UNCAGED

### Reprendre le contrôle. Comprendre la technologie. Libérer le matériel.

![Logo officiel Uncaged](./Images/uncaged.jpg)

*Un projet pédagogique développé dans le cadre du projet PIAF.*

[![Licence AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-blue.svg)](https://www.gnu.org/licenses/agpl-3.0.html)
![Python](https://img.shields.io/badge/Python-Automation-3776AB?logo=python&logoColor=white)
![FFmpeg](https://img.shields.io/badge/FFmpeg-Video%20Processing-007808?logo=ffmpeg&logoColor=white)
![AI](https://img.shields.io/badge/AI-Qwen-8B5CF6)
![Hardware](https://img.shields.io/badge/Hardware-Reverse%20Engineering-orange)
![Status](https://img.shields.io/badge/Status-Research%20%26%20Development-blueviolet)

[Le projet](#1-le-projet) · [Intelligence artificielle](#6-intelligence-artificielle-et-reconnaissance-des-oiseaux) · [SAILU Converter](#7-sailu-converter-v4) · [Hardware](#8-reverse-engineering-matériel) · [Firmware](#11-guide-de-lecture-sauvegarde-et-flashage-du-firmware) · [Documentation](#16-documentation-licence-et-crédits)

---

> **Tout a commencé avec une mangeoire à oiseaux.**

Dans le cadre du [projet PIAF – Projet d'Intelligence Artificielle appliquée à la Faune](https://www.lycee-cormontaigne-metz.fr/2026/06/16/piaf-les-cordees-de-la-reussite-prennent-leur-envol/), le lycée Louis de Cormontaigne de Metz explore les possibilités offertes par l'intelligence artificielle pour observer, identifier et étudier les oiseaux présents dans son environnement.

Mais derrière une simple caméra connectée se cache un écosystème technologique beaucoup plus complexe.

Des formats vidéo propriétaires, un firmware fermé, une application dépendante de services externes, un fonctionnement matériel partiellement documenté et des données difficilement exploitables.

**Pourquoi dépendre entièrement d'un fabricant lorsque nous pouvons essayer de comprendre et de maîtriser notre propre matériel ?**

Plutôt que de remplacer la caméra, nous avons choisi de l'étudier.

Nous avons commencé par analyser ses fichiers, comprendre ses enregistrements vidéo, développer nos propres outils de conversion, expérimenter l'intelligence artificielle locale et explorer son architecture électronique.

C'est ainsi qu'est né **Uncaged**.

> Notre objectif : transformer un objet connecté fermé en un dispositif documenté, exploitable et, autant que possible, indépendant des services de son fabricant.

**Notre matériel. Notre code. Notre liberté.**

Comprendre pour mieux maîtriser. Expérimenter pour mieux apprendre.

---

# Sommaire

1. [Le projet](#1-le-projet)
2. [Une démarche pédagogique](#2-une-démarche-pédagogique)
3. [Architecture générale](#3-architecture-générale)
4. [Le matériel étudié](#4-le-matériel-étudié)
5. [Analyse des fichiers vidéo](#5-analyse-des-fichiers-vidéo)
6. [Intelligence artificielle et reconnaissance des oiseaux](#6-intelligence-artificielle-et-reconnaissance-des-oiseaux)
7. [SAILU Converter V4](#7-sailu-converter-v4)
8. [Reverse engineering matériel](#8-reverse-engineering-matériel)
9. [Architecture électronique](#9-architecture-électronique)
10. [Firmware et système embarqué](#10-firmware-et-système-embarqué)
11. [Guide de lecture, sauvegarde et flashage du firmware](#11-guide-de-lecture-sauvegarde-et-flashage-du-firmware)
12. [Technologies utilisées](#12-technologies-utilisées)
13. [Difficultés et enseignements](#13-difficultés-et-enseignements)
14. [Perspectives](#14-perspectives)
15. [Équipe](#15-équipe)
16. [Documentation, licence et crédits](#16-documentation-licence-et-crédits)

---

# 1. Le projet

**Uncaged** est un projet d'ingénierie inversée appliqué aux objets connectés, à l'intelligence artificielle et à l'observation de la biodiversité.

Il est développé dans le cadre du projet PIAF au lycée Louis de Cormontaigne de Metz.

Le projet associe plusieurs domaines techniques :

| Domaine | Objectif |
|---|---|
| Reverse engineering | Comprendre le fonctionnement d'un matériel propriétaire |
| Informatique embarquée | Étudier le système électronique et son firmware |
| Traitement vidéo | Récupérer et convertir les enregistrements |
| Intelligence artificielle | Analyser les images et reconnaître les oiseaux |
| Automatisation | Développer des outils pour traiter de grandes quantités de données |
| Cybersécurité | Étudier les communications et les mécanismes logiciels |
| Documentation | Rendre les découvertes accessibles et reproductibles |

L'idée n'est pas simplement de faire fonctionner une caméra différemment.

Nous souhaitons comprendre toute la chaîne technologique : de la capture d'une image par le capteur jusqu'à son exploitation par un modèle d'intelligence artificielle.

## Nos objectifs

1. Comprendre le fonctionnement de la caméra Sanilu BF002.
2. Récupérer et exploiter les enregistrements stockés sur sa carte microSD.
3. Identifier le format vidéo utilisé et développer un convertisseur indépendant.
4. Mettre en place une chaîne de traitement vidéo automatisée.
5. Expérimenter la reconnaissance visuelle des oiseaux avec une IA locale.
6. Étudier les faux positifs et améliorer la pertinence des analyses.
7. Explorer la carte électronique et identifier ses principaux composants.
8. Étudier les possibilités de sauvegarde et d'analyse du firmware.
9. Explorer les possibilités offertes par des firmwares alternatifs.
10. Documenter les résultats et partager les connaissances acquises.

---

# 2. Une démarche pédagogique

## Learning by Hacking — Apprendre en bidouillant

Uncaged est avant tout une expérimentation pédagogique.

Le projet place un élève de première Bac Pro CIEL dans une situation réelle de recherche et de développement.

Contrairement à un exercice classique, les problèmes rencontrés ne disposent pas nécessairement d'une solution connue.

Il faut observer, chercher, expérimenter, se tromper, comprendre les erreurs et recommencer.

Cette démarche permet de travailler sur des compétences concrètes :

- Administration et compréhension des systèmes informatiques.
- Programmation et automatisation en Python.
- Analyse de fichiers binaires.
- Utilisation d'outils de traitement multimédia.
- Intelligence artificielle et vision par ordinateur.
- Électronique et composants embarqués.
- Recherche documentaire et rédaction technique.
- Diagnostic et résolution de problèmes.

**L'objectif n'est pas uniquement d'obtenir un résultat : c'est de comprendre comment et pourquoi il fonctionne.**

---

# 3. Architecture générale

Pour comprendre Uncaged, il faut d'abord comprendre le parcours d'une vidéo.

La caméra capture son environnement et enregistre des séquences sur une carte microSD.

Ces enregistrements doivent ensuite être récupérés, convertis et préparés avant de pouvoir être analysés par l'intelligence artificielle.

## Architecture générale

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
                   PRÉPARATION
                  Extraction frames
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

Cette architecture représente le fonctionnement général visé par le projet. Certaines étapes peuvent évoluer selon les outils et modèles utilisés.

## Les grandes étapes

| Étape | Description | Technologie |
|---|---|---|
| Capture | Enregistrement de l'environnement | Sanilu BF002 |
| Stockage | Conservation des séquences | microSD |
| Récupération | Lecture des fichiers propriétaires | Python |
| Conversion | Extraction du flux vidéo | FFmpeg |
| Préparation | Extraction d'images exploitables | FFmpeg / Python |
| Analyse | Interprétation des images | Qwen multimodal |
| Exploitation | Étude des résultats | Python |

---

# 4. Le matériel étudié

![Caméra Sanilu BF002](./Images/camera_reelle.jpg)

*Caméra Sanilu BF002 étudiée dans le cadre du projet.*

## Sanilu BF002

Le matériel principal de notre étude est une caméra d'observation des oiseaux **Sanilu BF002**, commercialisée avec l'application mobile Bird Lover.

Cette caméra permet d'observer son environnement et d'enregistrer des séquences vidéo lors de certaines détections.

Elle constitue le point de départ de notre travail d'ingénierie inversée.

## Caractéristiques techniques

| Caractéristique | Valeur |
|---|---|
| Modèle | Sanilu BF002 |
| Résolution annoncée | Full HD 1920 × 1080 |
| Capteur annoncé | 2 mégapixels |
| Champ de vision annoncé | 130° |
| Vision nocturne | 6 LED infrarouges |
| Détection de mouvement | PIR |
| Détection de luminosité | Oui |
| Audio | Microphone et haut-parleur |
| Connectivité | Wi-Fi 2,4 GHz |
| Stockage | Carte microSD |
| Batterie annoncée | Lithium-ion 5 200 mAh |
| Alimentation | 5 V / 2 A |
| Connectique | USB-C |
| Recharge solaire | Compatible |

*Ces caractéristiques proviennent des informations disponibles sur le matériel et doivent être distinguées des mesures réalisées directement sur notre exemplaire.*

## Pourquoi étudier cette caméra ?

Notre objectif est de dépasser les limites imposées par l'écosystème logiciel d'origine.

Nous cherchons notamment à comprendre :

- Comment les enregistrements sont créés.
- Comment les fichiers sont organisés sur la carte SD.
- Quel codec vidéo est utilisé.
- Comment le matériel communique avec son environnement.
- Quels composants électroniques sont présents.
- Comment le système embarqué est organisé.

---

# 5. Analyse des fichiers vidéo

## Le problème des fichiers `.media`

L'une des premières difficultés rencontrées concerne le format des vidéos enregistrées par la caméra.

Au lieu de produire directement des fichiers MP4 classiques, la caméra stocke ses enregistrements dans des fichiers portant l'extension :

```text
.media
```

Cette extension ne correspond pas à un format vidéo standard directement exploitable par la plupart des lecteurs multimédias.

Nous avons donc commencé par analyser les fichiers bruts.

![Exemple de fichiers MEDIA originaux](./Images/exemple_fichiers_media_bruts.jpg)

## Analyse des données binaires

La première étape consiste à examiner le contenu des fichiers, notamment leur en-tête binaire.

Pour cela, plusieurs outils peuvent être utilisés :

- Éditeurs hexadécimaux.
- Format-Hex sous Windows.
- FFprobe.
- FFmpeg.
- Scripts Python.

L'objectif est de comprendre comment les données sont organisées et de déterminer si elles contiennent directement un flux vidéo exploitable.

Cette analyse a permis d'identifier un flux vidéo utilisant le codec **H.265 / HEVC**.

## Comprendre le codec H.265 / HEVC

HEVC signifie High Efficiency Video Coding.

Il s'agit d'un codec de compression vidéo permettant de conserver une bonne qualité d'image tout en réduisant la taille des fichiers.

Il est notamment utilisé pour les vidéos haute définition.

Dans notre cas, l'identification du flux HEVC a permis d'envisager une récupération des vidéos sans utiliser l'application mobile du fabricant.

## De `.media` vers `.mp4`

Le principe du traitement consiste à :

1. Lire le fichier original.
2. Identifier et gérer son en-tête éventuel.
3. Récupérer le flux vidéo HEVC.
4. Interpréter correctement les données avec FFmpeg.
5. Générer un fichier MP4 exploitable.

FFmpeg permet de manipuler des flux vidéo, d'extraire des images, de convertir des conteneurs et d'analyser les caractéristiques multimédias.

Exemple de commande d'analyse :

```bash
ffprobe -v error \
  -show_streams \
  -show_format \
  fichier.mp4
```

Cette commande permet notamment de récupérer :

- Le codec vidéo.
- La résolution.
- La fréquence d'images.
- La durée.
- Les informations relatives au conteneur.

![Difficultés rencontrées pendant l'analyse vidéo](./Images/image_pc_erreur.jpg)

## Les difficultés rencontrées

Les premiers essais ont révélé plusieurs problèmes :

- Des fichiers impossibles à lire directement.
- Des en-têtes non standards.
- Des erreurs de décodage.
- Des différences entre la fréquence d'images demandée et celle réellement présente.
- Des fichiers nécessitant un traitement particulier.

Plus de 500 Go de données ont été étudiés dans le cadre des expérimentations.

Ces difficultés ont conduit au développement d'un outil dédié : **SAILU Converter**.

---

# 6. Intelligence artificielle et reconnaissance des oiseaux

![Analyse d'image avec Qwen](./Images/qwen_image.jpg)

Après avoir récupéré les vidéos, nous pouvons commencer à exploiter leur contenu.

L'objectif est de permettre à une intelligence artificielle d'analyser les images capturées par la caméra afin de déterminer si un oiseau est présent et, lorsque les informations visuelles le permettent, d'aider à son identification.

## 6.1 Pourquoi utiliser une IA locale ?

L'utilisation d'une intelligence artificielle locale présente plusieurs avantages :

- Les images peuvent être analysées directement sur notre machine.
- Il n'est pas nécessaire d'envoyer systématiquement les vidéos vers un service cloud.
- Les données restent sous notre contrôle.
- Nous pouvons expérimenter différents modèles.
- Le traitement peut être automatisé.
- Nous pouvons adapter les instructions données au modèle.

Le projet expérimente notamment les modèles de la famille **Qwen**.

## 6.2 Qu'est-ce que Qwen ?

[Qwen](https://github.com/QwenLM) est une famille de modèles d'intelligence artificielle développée par Alibaba Cloud.

Certains modèles sont spécialisés dans le traitement du texte, tandis que d'autres sont multimodaux.

Un modèle multimodal peut travailler avec plusieurs types de données, notamment du texte et des images.

C'est cette capacité qui nous intéresse.

Un modèle Qwen compatible avec les images peut recevoir une photographie et produire une description de son contenu.

### Exemple d'analyse

**Image envoyée au modèle :**

Une photographie d'une mangeoire contenant un petit oiseau.

**Question envoyée au modèle :**

```text
Analyse cette photographie.

1. Un oiseau est-il visible ?
2. Décris les caractéristiques visibles.
3. Décris sa position dans l'image.
4. Indique les éléments qui permettent éventuellement
   de proposer une identification.
5. Si l'image ne permet pas une identification fiable,
   indique que l'espèce est incertaine.

Ne donne pas de réponse inventée.
```

**Exemple de résultat illustratif :**

```text
Présence d'un oiseau : Oui

Description :
Un petit oiseau est visible sur la mangeoire.

Position :
Partie centrale de l'image.

Identification :
L'image présente des caractéristiques compatibles
avec plusieurs espèces communes.

Confiance :
Identification de l'espèce insuffisamment certaine.
```

*Cet exemple illustre le type de réponse recherché. Il ne constitue pas un résultat de mesure réellement obtenu.*

## 6.3 Comment fonctionne la chaîne d'analyse ?

Une vidéo complète n'est pas nécessairement envoyée directement à un modèle de vision.

Il faut d'abord préparer les données.

La méthode générale est la suivante.

### Étape 1 — Récupérer la vidéo

La caméra produit des fichiers `.media`.

Ils sont convertis en MP4 avec notre outil SAILU Converter.

### Étape 2 — Extraire les images

Une vidéo est composée d'une succession d'images appelées *frames*.

Nous pouvons donc sélectionner certaines images pour les transmettre au modèle.

Par exemple :

```text
video.mp4
    |
    +-- frame_001.jpg
    +-- frame_002.jpg
    +-- frame_003.jpg
    +-- frame_004.jpg
    +-- frame_005.jpg
```

FFmpeg permet d'effectuer cette opération.

Exemple d'extraction d'images :

```bash
ffmpeg -i video.mp4 -vf fps=1 images/frame_%04d.jpg
```

Cette commande extrait une image par seconde.

La fréquence d'extraction peut être adaptée selon la durée des vidéos et les besoins de l'analyse.

### Étape 3 — Envoyer les images à Qwen

Les images extraites peuvent ensuite être transmises à un modèle Qwen compatible avec la vision.

Le modèle analyse les éléments visuels et répond aux instructions fournies.

Il peut notamment :

- Décrire les éléments présents.
- Indiquer si un oiseau est visible.
- Décrire sa position.
- Relever certaines caractéristiques visuelles.
- Proposer une identification lorsque les informations sont suffisantes.
- Signaler les cas ambigus.

### Étape 4 — Exploiter les réponses

Les résultats peuvent être récupérés et organisés pour faciliter leur exploitation.

Exemple de structure JSON :

```json
{
  "image": "frame_0001.jpg",
  "bird_present": true,
  "description": "Petit oiseau visible sur une mangeoire",
  "position": "centre",
  "species": "indeterminee",
  "analysis_status": "to_review"
}
```

*Structure illustrative proposée pour standardiser les résultats. Elle ne décrit pas nécessairement le format actuellement utilisé par le programme.*

## 6.4 Qwen et YOLO : quelle différence ?

Il est important de distinguer deux approches de vision par ordinateur.

| Fonction | Qwen multimodal | YOLO |
|---|---|---|
| Comprendre une image | Oui | Pas son objectif principal |
| Décrire une scène | Oui | Non |
| Répondre à une question | Oui | Non |
| Reconnaître des objets | Selon le modèle et la tâche | Oui |
| Localiser les objets | Selon les capacités du modèle | Oui |
| Produire des bounding boxes | Selon le modèle utilisé | Oui |
| Identifier une espèce | Possible si le modèle le permet | Nécessite un modèle entraîné pour cela |

**Qwen est particulièrement intéressant pour interpréter et expliquer une image.**

**YOLO est particulièrement intéressant pour localiser rapidement des objets dans une image.**

Ces deux approches peuvent être complémentaires.

Une architecture évoluée pourrait utiliser un détecteur spécialisé pour repérer les oiseaux, puis un modèle multimodal pour analyser les images sélectionnées.

Cependant, cela constitue une piste d'évolution et non une fonctionnalité que nous déclarons déjà opérationnelle.

## 6.5 Comprendre les faux positifs

![Exemple de faux positif](./Images/faux_positif.jpg)

Une caméra utilisant un détecteur de mouvement peut déclencher un enregistrement sans qu'un oiseau soit réellement présent.

Plusieurs éléments peuvent provoquer ce phénomène :

- Le mouvement des feuilles.
- Les variations de luminosité.
- Les changements d'ombres.
- Les mouvements d'autres éléments de l'environnement.
- Les variations météorologiques.

C'est ce que l'on appelle un **faux positif**.

Notre objectif est d'étudier ces situations et de limiter les analyses inutiles.

L'intelligence artificielle peut apporter une seconde étape de vérification :

```text
       DÉCLENCHEMENT CAMÉRA
                |
                v
         ENREGISTREMENT
                |
                v
          CONVERSION MP4
                |
                v
          EXTRACTION IMAGE
                |
                v
          ANALYSE PAR IA
                |
          +-----+-----+
          |           |
          v           v
     Oiseau visible   Pas d'oiseau
          |           |
          v           v
    Observation    Faux positif
```

Il faut toutefois garder à l'esprit qu'un modèle peut également se tromper.

Une image floue, un oiseau partiellement caché ou une mauvaise luminosité peuvent rendre l'identification difficile.

L'IA doit donc être considérée comme un outil d'aide à l'analyse et non comme une vérité absolue.

## 6.6 Modèles et environnement logiciel

Le projet utilise une IA de la famille Qwen, avec un modèle annoncé comme Qwen 27B dans nos expérimentations.

La référence exacte et la variante multimodale doivent être précisées à partir du modèle réellement installé.

C'est un point important : un modèle Qwen uniquement textuel ne peut pas analyser directement une photographie.

Pour exploiter des images, il faut utiliser une variante compatible avec la vision.

| Composant | Rôle |
|---|---|
| Qwen multimodal | Analyse et interprétation des images |
| Python | Automatisation du traitement |
| FFmpeg | Préparation et extraction des images |
| Images JPG | Entrées visuelles du modèle |
| Prompts | Instructions données à l'IA |
| Résultats structurés | Exploitation des analyses |

![Analyse visuelle d'un oiseau avec Qwen](./Images/qwen_analyse_oiseau.jpg)

## 6.7 Perspectives pour la reconnaissance des espèces

À terme, nous souhaitons aller plus loin que la simple détection d'un oiseau.

Plusieurs améliorations peuvent être étudiées :

- Reconnaissance des espèces présentes dans la région Grand Est.
- Constitution d'une base de données d'observations.
- Analyse des heures de passage.
- Comparaison des observations sur plusieurs jours.
- Filtrage des séquences inutiles.
- Association des observations à des métadonnées.
- Évaluation des erreurs d'identification.
- Utilisation éventuelle d'un détecteur spécialisé entraîné sur des oiseaux.

L'objectif final est de disposer d'une chaîne d'observation intelligente, compréhensible et maîtrisée.

---

# 7. SAILU Converter V4

![Interface de SAILU Converter V4](./Images/app_converter_sailu_image.jpg)

## Présentation

**SAILU Converter V4** est un logiciel développé dans le cadre du projet Uncaged.

Il permet de parcourir une carte microSD ou un dossier local afin de retrouver les enregistrements propriétaires `.media` et de les convertir automatiquement en fichiers MP4.

L'objectif est de simplifier le traitement de grandes quantités de vidéos sans devoir convertir manuellement chaque fichier.

Le logiciel est conçu pour travailler sur une arborescence complète.

## Fonctionnalités

- Sélection d'un dossier source.
- Recherche récursive des fichiers `.media`.
- Détection des enregistrements présents dans les sous-dossiers.
- Conversion automatisée par lots.
- Suivi de la progression.
- Journalisation des opérations.
- Comptabilisation des réussites et des erreurs.
- Conservation des fichiers originaux.
- Suivi des conversions déjà réalisées.

## Tutoriel d'utilisation

### 1. Sélectionner le dossier source

Lancez SAILU Converter V4.

Dans la section **Carte SD / Dossier source**, cliquez sur le bouton :

`CHOISIR LA RACINE`

Sélectionnez ensuite la racine de votre carte microSD ou le dossier contenant les enregistrements.

![Interface principale de SAILU Converter V4](./Images/tuto_app_01.jpg)

![Sélection du dossier source dans Windows](./Images/tuto_app_02.jpg)

### 2. Scanner les fichiers

Une fois le dossier sélectionné, cliquez sur :

`SCANNER TOUT LE DOSSIER`

Le logiciel parcourt les dossiers et sous-dossiers à la recherche des fichiers `.media`.

Le compteur **Détectées** indique le nombre de fichiers identifiés.

![Scan des fichiers MEDIA](./Images/tuto_app_03.png)

### 3. Lancer les conversions

Cliquez sur :

`CONVERTIR TOUT`

Le logiciel démarre alors le traitement des fichiers détectés.

![Lancement de la conversion](./Images/tuto_app_04.jpg)

La progression peut être suivie directement depuis l'interface.

Le journal en direct permet de consulter les opérations réalisées.

### 4. Consulter le résultat

À la fin du traitement, une fenêtre récapitulative indique le bilan des opérations :

- Réussies.
- Erreurs.
- Ignorées.

![Bilan des conversions](./Images/tuto_app_05.jpg)

### 5. Récupérer les vidéos

Le dossier `MP4` est créé dans le répertoire source.

![Dossier MP4 généré](./Images/tuto_app_06.jpg)

Les fichiers convertis sont regroupés dans ce dossier.

Un fichier d'état :

```text
.sailu_state.json
```

permet également de conserver des informations sur les conversions déjà réalisées.

![Résultat final de la conversion](./Images/tuto_app_final.jpg)

**Important :** les fichiers originaux `.media` et `.info` sont conservés afin de ne pas perdre les données enregistrées par la caméra.

---

# 8. Reverse engineering matériel

Après l'analyse logicielle, nous avons décidé d'étudier directement le matériel.

L'objectif est de comprendre ce qui se trouve à l'intérieur de la caméra et d'identifier les composants qui permettent son fonctionnement.

![Vue générale de la carte électronique](./Images/carte_mere.jpg)

Cette étape permet de passer d'une simple utilisation du produit à une compréhension de son architecture électronique.

## Pourquoi démonter le matériel ?

L'analyse matérielle peut permettre de découvrir :

- Le processeur principal.
- Les composants de mémoire.
- Les interfaces de communication.
- Les circuits d'alimentation.
- Les connecteurs des différents périphériques.
- Les points de test présents sur le circuit imprimé.

L'identification des composants constitue également une étape importante pour comprendre le firmware et le système embarqué.

## Identification de la carte

Le circuit imprimé présente notamment le marquage :

```text
NX-202207-V1.0.7
```

Nous avons réalisé plusieurs observations et relevés visuels afin de documenter les différents éléments de la carte.

## Documentation recto-verso du PCB

Afin de documenter correctement le circuit imprimé, les deux faces de la carte sont présentées côte à côte.

| Face 1 du PCB | Face 2 du PCB |
|:---:|:---:|
| ![Première face de la carte mère](./Images/carte_mere_01.jpeg) | ![Seconde face de la carte mère](./Images/carte_mere_02.jpeg) |

Cette présentation permet de comparer les différentes faces du circuit imprimé et de mieux comprendre l'organisation des composants.

---

# 9. Architecture électronique

L'étude de la carte mère permet d'identifier plusieurs zones fonctionnelles.

## Face alimentation et connectique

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

## Face processeur et stockage

Les principaux éléments étudiés sont :

| Élément | Identification |
|---|---|
| SoC | Ingenic T31, à confirmer |
| Mémoire Flash | Composant SPI à identifier précisément |
| Lecteur | MicroSD |
| LED | Connecteur W_LED |
| Connectique | Connecteur CUT |
| Zones de test | Points de mesure et de débogage |

## Le processeur Ingenic T31

L'Ingenic T31 est une famille de systèmes sur puce destinée notamment aux applications de vidéo embarquée.

L'identification de ce composant est importante pour comprendre :

- L'architecture du système.
- Les possibilités de traitement vidéo.
- Les ressources matérielles disponibles.
- Le fonctionnement du firmware.
- Les possibilités d'analyse logicielle.

**Attention :** l'identification du SoC de notre exemplaire reste à confirmer par la lecture de ses références physiques.

## Outillage électronique

Pour documenter et étudier les composants, nous disposons notamment de différents adaptateurs et accessoires de test.

| Matériel | Fonction |
|---|---|
| Pince SOIC8 / SOP8 | Interface de test pour mémoire |
| Support SOP16 | Support de composants |
| Adaptateur ZIF | Adaptation et maintien de composants |
| Adaptateur PCB 2×4 broches | Interface de connexion |

Ces équipements font partie de notre environnement d'expérimentation électronique.

---

# 10. Firmware et système embarqué

Une caméra connectée ne se limite pas à son circuit électronique.

Elle embarque également un environnement logiciel permettant de gérer les différents composants.

Cet environnement est généralement constitué de plusieurs couches :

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

## Ce que nous cherchons à comprendre

Notre travail porte notamment sur :

- L'organisation du firmware.
- Les informations de version.
- L'environnement logiciel embarqué.
- Les composants système.
- Les services de communication.
- La gestion du stockage.
- Les éventuelles dépendances aux services du fabricant.

L'utilisation d'un système Linux embarqué est une hypothèse de travail qui doit être confirmée par l'analyse du firmware.

## Solutions alternatives étudiées

Nous nous intéressons également à des projets permettant de mieux comprendre les systèmes de caméras IP.

| Projet | Description |
|---|---|
| [OpenIPC](https://openipc.org/) | Projet de firmware ouvert pour certaines caméras IP |
| [Thingino](https://thingino.com/) | Projet de firmware alternatif pour certains matériels embarqués |

Ces projets constituent des pistes d'étude.

Leur compatibilité avec la Sanilu BF002 n'est pas établie.

L'objectif est d'abord de documenter précisément le matériel et de comprendre son fonctionnement avant d'envisager une éventuelle alternative logicielle.

---

# 11. Guide de lecture, sauvegarde et flashage du firmware

## Projet Uncaged — PIAF

Ce chapitre documente les recherches menées autour de la mémoire Flash SPI de la carte mère `NX-202207-V1.0.7` de la caméra Sanilu BF002.

L'objectif est d'étudier les possibilités de lecture, de sauvegarde du firmware d'origine et, à terme, d'installation d'un firmware libre compatible avec le matériel.

Les projets OpenIPC et Thingino font partie des solutions étudiées.

**Important :** cette documentation décrit une démarche expérimentale. La présence d'un processeur Ingenic T31, la référence exacte de la mémoire Flash et la compatibilité des firmwares doivent être confirmées sur l'exemplaire étudié. Aucune compatibilité avec OpenIPC ou Thingino n'est considérée comme acquise.

## 11.1 Objectif et architecture matérielle

La carte électronique étudiée porte le marquage :

```text
NX-202207-V1.0.7
```

Le travail porte sur l'identification de ses principaux composants et de sa mémoire non volatile.

La mémoire Flash SPI peut contenir plusieurs éléments essentiels au fonctionnement de la caméra :

- Le bootloader.
- Le noyau du système.
- Le système de fichiers.
- Les paramètres de configuration.
- Les données propres au matériel.

Une sauvegarde complète permet de conserver une copie du contenu d'origine avant toute expérimentation.

L'enjeu est de comprendre l'organisation de la mémoire avant d'envisager une modification logicielle.

## 11.2 Matériel et logiciels étudiés

| Équipement | Utilisation |
|---|---|
| Carte Sanilu BF002 | Matériel cible de l'étude |
| Programmateur CH341A | Programmateur USB pour mémoires compatibles |
| Pince SOIC8 / SOP8 | Interface de test pour mémoire |
| Câble nappe 8 conducteurs | Liaison entre la pince et l'adaptateur |
| Adaptateur PCB 2×4 broches | Interface de connexion |
| Support ZIF | Maintien d'un composant compatible |
| Support OTS-16-03 | Adaptation de certains composants |
| PC sous Linux | Environnement de travail |
| PC sous Windows | Environnement de travail alternatif |
| flashrom | Outil de lecture et de programmation compatible |
| NeoProgrammer | Logiciel de programmation sous Windows |
| AsProgrammer | Autre logiciel de programmation sous Windows |

La référence du composant mémoire doit être identifiée avant de choisir la configuration logicielle et matérielle.

## 11.3 Sécurité et précautions matérielles

La programmation d'une mémoire Flash nécessite de connaître précisément les caractéristiques électriques du composant.

Une mauvaise connexion ou une tension incorrecte peut endommager définitivement la mémoire ou la carte électronique.

Les points suivants sont indispensables :

**Alimentation de la carte**

La batterie et le câble USB-C doivent être déconnectés avant toute intervention sur la mémoire.

La carte ne doit pas être alimentée simultanément par son alimentation normale et par le programmateur.

**Tension logique**

La tension de fonctionnement de la mémoire doit être vérifiée à partir de sa référence et de sa documentation technique.

Le niveau de 3,3 V mentionné dans nos recherches ne doit pas être considéré comme universel pour toutes les puces Flash.

Certains programmateurs CH341A peuvent présenter des différences de conception et de tension sur leurs lignes de données.

Il faut vérifier la compatibilité électrique de l'ensemble du matériel avant toute connexion.

**Risques électriques**

Une mauvaise orientation ou un mauvais contact peut provoquer un court-circuit ou une alimentation incorrecte.

Toute intervention doit être réalisée avec un équipement adapté, un environnement antistatique et un encadrement technique approprié.

**Sauvegarde**

Le firmware d'origine doit être sauvegardé avant toute tentative de modification.

Une seule lecture ne suffit pas à démontrer l'intégrité d'une sauvegarde.

**Compatibilité**

Un firmware destiné à un autre modèle de caméra utilisant un processeur similaire n'est pas nécessairement compatible.

La référence du SoC, la mémoire Flash, le capteur d'image, les périphériques et la disposition des partitions doivent être étudiés.

## 11.4 Identification de la mémoire Flash

La première phase des recherches consiste à identifier précisément le composant mémoire présent sur la carte mère.

Les informations à relever comprennent :

| Information | Objectif |
|---|---|
| Fabricant | Identifier le constructeur de la mémoire |
| Référence | Déterminer le modèle exact |
| Capacité | Connaître la taille disponible |
| Boîtier | Identifier le format physique |
| Tension | Vérifier les caractéristiques électriques |
| Interface | Confirmer la compatibilité SPI |
| Documentation | Retrouver la fiche technique officielle |

Des fabricants tels que Winbond ou GigaDevice commercialisent notamment des mémoires Flash SPI.

Les références `W25Q64` et `W25Q128` sont citées comme exemples de composants possibles, et non comme identification confirmée de la mémoire présente sur notre caméra.

## 11.5 Lecture et sauvegarde du firmware d'origine

La lecture de la mémoire constitue une étape essentielle de l'étude.

L'objectif est d'obtenir une image binaire du contenu de la mémoire Flash.

Cette sauvegarde, appelée *dump*, permet de conserver une copie de référence pour les analyses ultérieures.

La démarche documentaire prévoit :

1. Identifier la référence exacte de la mémoire.
2. Vérifier la compatibilité du programmateur et des interfaces.
3. Effectuer une première lecture.
4. Enregistrer le résultat dans un fichier binaire.
5. Réaliser une seconde lecture indépendante.
6. Comparer les deux fichiers.
7. Conserver les sauvegardes dans plusieurs emplacements.

Exemples de noms de fichiers utilisés pour organiser les sauvegardes :

```text
firmware_origine_01.bin
firmware_origine_02.bin
```

### Vérification de l'intégrité

La comparaison des empreintes cryptographiques permet de vérifier que les deux sauvegardes contiennent les mêmes données.

Sous Linux :

```bash
sha256sum firmware_origine_01.bin
sha256sum firmware_origine_02.bin
```

Sous Windows PowerShell :

```powershell
Get-FileHash .\firmware_origine_01.bin -Algorithm SHA256
Get-FileHash .\firmware_origine_02.bin -Algorithm SHA256
```

Les deux empreintes SHA-256 doivent être identiques.

Dans le cas contraire, l'intégrité des sauvegardes n'est pas démontrée et l'analyse doit être suspendue jusqu'à obtention de lectures cohérentes.

La sauvegarde d'origine doit être conservée dans un emplacement sécurisé, séparé du matériel étudié.

## 11.6 Étude des firmwares libres

Deux projets sont particulièrement intéressants dans le cadre de nos recherches.

### OpenIPC

[Site officiel OpenIPC](https://openipc.org/)

OpenIPC est un projet communautaire proposant des solutions de firmware ouvert pour certaines caméras IP.

Le projet vise notamment à donner davantage de contrôle sur les systèmes embarqués et leur fonctionnement.

Pour notre étude, les points à vérifier sont :

- La prise en charge du SoC réellement présent.
- La compatibilité avec le capteur d'image.
- La prise en charge du stockage.
- La gestion des interfaces réseau.
- La compatibilité du matériel périphérique.
- La méthode de récupération après un échec de démarrage.

### Thingino

[Site officiel Thingino](https://thingino.com/)

Thingino est un autre projet de firmware alternatif destiné à certains matériels de vidéosurveillance et systèmes embarqués.

Il constitue une piste d'étude complémentaire.

Les recherches portent sur :

- Les processeurs compatibles.
- Les architectures matérielles prises en charge.
- Les pilotes disponibles.
- Les fonctionnalités vidéo.
- Les interfaces réseau.
- Les possibilités de personnalisation.

### Comparaison des projets

| Critère | OpenIPC | Thingino |
|---|---|---|
| Type de projet | Firmware ouvert | Firmware alternatif |
| Domaine | Caméras IP | Caméras et systèmes embarqués compatibles |
| Compatibilité T31 | À vérifier selon la cible | À vérifier selon la cible |
| Compatibilité BF002 | Non démontrée | Non démontrée |
| Documentation | Site et dépôt du projet | Site et dépôt du projet |
| État dans Uncaged | Étude | Étude |

**La présence d'un processeur similaire ne suffit pas à garantir la compatibilité d'un firmware.**

## 11.7 Préparation et validation d'une image firmware

Avant toute tentative de modification, une image firmware doit être vérifiée.

Les informations importantes sont :

- La cible matérielle exacte.
- La famille du processeur.
- La capacité de la mémoire.
- Le format de l'image.
- La disposition des partitions.
- La présence des éléments de démarrage.
- Les éventuelles données propres au capteur et à la connectivité.

Les capacités de 8 Mo et 16 Mo sont mentionnées uniquement comme exemples.

| Capacité nominale | Taille correspondante |
|---|---:|
| 8 Mio | 8 388 608 octets |
| 16 Mio | 16 777 216 octets |

La taille du fichier ne garantit pas sa compatibilité.

Une image peut avoir la bonne taille tout en contenant un bootloader, un noyau ou des partitions incompatibles avec la carte.

Les données de configuration d'origine doivent également être identifiées et préservées lorsque la documentation du projet concerné l'exige.

Aucune image ne doit être considérée comme adaptée uniquement parce qu'elle est destinée à un Ingenic T31.

## 11.8 Réécriture et vérification de la mémoire

La réécriture du firmware constitue une opération distincte de la lecture.

Elle ne doit être envisagée qu'après :

- L'identification confirmée du matériel.
- La sauvegarde vérifiée du contenu d'origine.
- La validation de la compatibilité logicielle.
- La vérification des caractéristiques électriques.
- L'identification des conditions de récupération en cas d'échec.

Les opérations de programmation de mémoire comportent généralement trois phases :

| Phase | Signification |
|---|---|
| Erase | Effacement de la mémoire |
| Write | Écriture des données |
| Verify | Comparaison entre les données attendues et les données enregistrées |

Une vérification réussie confirme la correspondance des données écrites avec l'image fournie. Elle ne garantit pas, à elle seule, que la caméra démarrera correctement.

La procédure de flashage sur la Sanilu BF002 reste expérimentale et ne doit pas être présentée comme une opération validée tant qu'un essai complet et documenté n'a pas été réalisé.

## 11.9 Contrôle après intervention

Après toute intervention matérielle, plusieurs éléments doivent être contrôlés avant de remettre le matériel en fonctionnement :

- L'état physique de la carte.
- L'absence de connecteurs ou de composants endommagés.
- Le retrait de tous les accessoires de programmation.
- La conformité du remontage.
- La disponibilité d'une méthode documentée de diagnostic.

Un éventuel premier démarrage doit être observé à partir d'interfaces connues et documentées.

Les interfaces série UART, lorsqu'elles sont identifiées, peuvent contribuer à l'analyse du démarrage.

La détection réseau peut également être étudiée lorsque le firmware prend en charge les interfaces correspondantes.

Une interface web ne doit pas être considérée comme accessible tant que le démarrage et la configuration réseau n'ont pas été vérifiés.

## 11.10 Checklist de validation

| Statut | Point de contrôle | Condition de validation |
|---|---|---|
| [ ] | Identification de la mémoire | Référence exacte relevée |
| [ ] | Caractéristiques électriques | Compatibilité documentée |
| [ ] | Alimentation | Batterie et USB-C déconnectés pendant l'intervention |
| [ ] | Programmateur | Compatibilité vérifiée |
| [ ] | Sauvegarde initiale | Premier dump conservé |
| [ ] | Seconde sauvegarde | Deuxième dump indépendant |
| [ ] | Intégrité | Empreintes SHA-256 identiques |
| [ ] | Identification du SoC | Référence physique confirmée |
| [ ] | Firmware alternatif | Compatibilité matérielle documentée |
| [ ] | Capacité mémoire | Taille et organisation vérifiées |
| [ ] | Données d'origine | Configuration et informations nécessaires préservées |
| [ ] | Validation finale | Démarrage et fonctionnement documentés |

## État actuel des recherches

Le travail sur le firmware est une partie exploratoire du projet Uncaged.

Les étapes de documentation matérielle et d'identification des composants constituent des prérequis.

La sauvegarde de référence, l'identification complète des partitions et la validation de la compatibilité d'un firmware alternatif doivent être documentées avant de considérer une installation comme réalisée.

L'objectif est de privilégier une démarche reproductible, mesurable et respectueuse du matériel étudié.

---

# 12. Technologies utilisées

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
| YOLO | Piste complémentaire pour la détection spécialisée d'objets |

## Électronique et analyse

| Outil / composant | Utilisation |
|---|---|
| Pince SOIC8 / SOP8 | Interface de test pour mémoire |
| Support SOP16 | Support de composants |
| Adaptateur ZIF | Adaptation et maintien de composants |
| Adaptateur PCB 2×4 | Interface de connexion |
| CH341A | Programmateur USB pour mémoires compatibles |
| flashrom | Outil de lecture et programmation |
| NeoProgrammer | Logiciel de programmation sous Windows |
| AsProgrammer | Logiciel de programmation sous Windows |
| Éditeur hexadécimal | Analyse des données binaires |

---

# 13. Difficultés et enseignements

Un projet de recherche ne se déroule pas toujours comme prévu.

Plusieurs difficultés ont été rencontrées au cours des expérimentations.

| Difficulté | Travail réalisé |
|---|---|
| Fichiers `.media` illisibles | Analyse de leur structure et identification du flux vidéo |
| Conversion vidéo complexe | Développement de SAILU Converter |
| Grande quantité de données | Automatisation du traitement |
| Erreurs FFmpeg | Analyse des paramètres et des flux |
| Déclenchements inutiles | Étude des faux positifs |
| Identification des composants | Observation et documentation de la carte |
| Firmware propriétaire | Recherche et analyse de l'environnement embarqué |
| Compatibilité des firmwares alternatifs | Étude des architectures et des composants requis |

## Ce que nous avons appris

Ces expérimentations nous ont permis de mieux comprendre plusieurs domaines :

- La structure des fichiers et des flux multimédias.
- Le fonctionnement des codecs vidéo.
- L'automatisation de tâches complexes.
- Les possibilités et les limites des modèles multimodaux.
- Les difficultés liées à la reconnaissance visuelle.
- L'organisation d'un système électronique embarqué.
- Les principes de conservation et de sauvegarde des firmwares.
- La méthodologie de recherche technique.

---

# 14. Perspectives

Uncaged est un projet évolutif.

Certaines fonctionnalités sont déjà expérimentées, tandis que d'autres nécessitent encore des recherches et des validations.

## Travaux réalisés et expérimentés

- [x] Étude de la caméra Sanilu BF002.
- [x] Observation et classement des fichiers `.media`.
- [x] Identification du codec H.265 / HEVC.
- [x] Premiers essais de récupération vidéo.
- [x] Développement de SAILU Converter V4.
- [x] Automatisation de la conversion par lots.
- [x] Expérimentations d'analyse visuelle avec Qwen.
- [x] Étude des faux positifs.
- [x] Documentation photographique de la carte électronique.

## Recherches en cours ou à approfondir

- [ ] Identification définitive des composants électroniques.
- [ ] Confirmation du SoC et de son architecture.
- [ ] Analyse approfondie du firmware.
- [ ] Identification précise de la mémoire Flash.
- [ ] Étude des communications réseau.
- [ ] Vérification de la compatibilité avec un firmware alternatif.
- [ ] Amélioration de la chaîne de reconnaissance des oiseaux.
- [ ] Évaluation de la fiabilité des identifications.
- [ ] Structuration d'une base de données d'observations.
- [ ] Automatisation complète du traitement des vidéos.
- [ ] Documentation des sauvegardes du firmware d'origine.
- [ ] Évaluation des possibilités offertes par OpenIPC et Thingino.

## Notre vision

À terme, nous souhaitons construire un environnement permettant de :

1. Récupérer automatiquement les enregistrements.
2. Convertir les vidéos sans dépendre de l'application propriétaire.
3. Analyser les images avec une intelligence artificielle locale.
4. Identifier les oiseaux avec une fiabilité mesurable.
5. Conserver et exploiter les observations.
6. Mieux comprendre le fonctionnement du matériel.
7. Étudier les possibilités d'utilisation d'un firmware libre compatible.

Le but est de construire une solution cohérente, documentée et évolutive.

---

# 15. Équipe

Uncaged est développé dans le cadre du projet PIAF au lycée Louis de Cormontaigne de Metz.

## Matthieu Farcot

**Développeur senior et responsable du projet**

Lycée Louis de Cormontaigne — Metz.

## Moadh Kamel

**Développeur junior — Élève de première Bac Pro CIEL**

Participation au développement des outils, à l'analyse technique, à l'expérimentation, à l'automatisation et à la documentation du projet.

---

# 16. Documentation, licence et crédits

## Licence

Ce projet est distribué sous licence :

**GNU Affero General Public License v3.0 (AGPL-3.0-only)**

Cette licence permet notamment de consulter, modifier et redistribuer le code dans les conditions définies par la licence.

Elle impose également des obligations spécifiques lorsque le logiciel est utilisé à travers un réseau.

Retrouvez le texte complet :

[GNU Affero General Public License v3.0](https://www.gnu.org/licenses/agpl-3.0.html)

## Informations du projet

| Information | Détail |
|---|---|
| Nom | Uncaged |
| Projet associé | PIAF |
| Établissement | Lycée Louis de Cormontaigne – Metz |
| Année | 2026 |
| Domaine | Intelligence artificielle et ingénierie inversée |
| Langage principal | Python |
| Traitement vidéo | FFmpeg |
| Intelligence artificielle | Qwen |
| Licence | AGPL-3.0-only |
| Identifiant SPDX | `AGPL-3.0-only` |

## Remerciements

Nous remercions les personnes qui rendent possible le projet PIAF et les initiatives pédagogiques permettant aux élèves de travailler sur des problématiques techniques réelles.

Nous remercions également les communautés open source qui partagent leurs connaissances, leurs outils et leurs recherches.

---

**UNCAGED — Notre matériel. Notre code. Notre liberté.**

*Comprendre la technologie, ne plus la subir.*

![Logo officiel Uncaged](./Images/uncaged.jpg)
