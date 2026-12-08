# Uncaged

**Projet d'ingénierie inversée appliquée au projet PIAF (Projet d'Intelligence Artificielle appliquée à la Faune).**

Tout a commencé avec une mangeoire à oiseaux.


Dans le cadre du [projet PIAF](https://www.lycee-cormontaigne-metz.fr/2026/06/16/piaf-les-cordees-de-la-reussite-prennent-leur-envol/], le lycée Louis de Cormontaigne de Metz utilise l'intelligence artificielle pour observer et identifier les oiseaux présents dans son environnement.


Mais derrière une simple caméra connectée se cache un écosystème propriétaire : formats vidéo non documentés, dépendance au cloud, accès restreint aux flux vidéo et firmware fermé.


Comment exploiter pleinement un matériel dont nous ne maîtrisons pas le fonctionnement ?


Plutôt que de remplacer la caméra, nous avons décidé de la comprendre, de la démonter, d'analyser ses logiciels et de développer nos propres outils.


C'est ainsi qu'est né Uncaged, un projet pédagogique d'ingénierie inversée.


Notre ambition : transformer un objet connecté fermé en un dispositif ouvert, documenté, maîtrisable et indépendant des services de son fabricant.


**Notre matériel. Notre code. Notre liberté.**

![Logo](./Images/uncaged.jpg)

## Présentation du projet

Uncaged est un projet d'ingénierie inversée visant à reprendre le contrôle de caméras connectées, en s'affranchissant des logiciels propriétaires et des services cloud imposés par les fabricants.

Mené avec un élève de Bac Pro CIEL (Cybersécurité, Informatique et réseaux, Électronique), ce projet pédagogique s’appuie sur l’exploration matérielle, l’analyse des firmwares et le développement de solutions 100 % libres. Il permet de mobiliser des compétences en électronique, en programmation embarquée et en cybersécurité, tout en promouvant la liberté numérique, le partage des connaissances et l’indépendance technologique. La caméra étant utilisée dans un cadre scolaire, nous devions nous assurer que les conditions générales d'utilisation de la partie Cloud de la solution soit à 100% conforme avec nos attentes en matière de conformité au RGPD.

## Équipe du projet

- **Matthieu Farcot** — Développeur senior et responsable du projet, Lycée Louis de Cormontaigne, Metz.
- **Moadh Kamel** — Développeur junior, élève de première Bac Pro CIEL, Lycée Louis de Cormontaigne, Metz.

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

Le projet a été tenu dans le cadre d'un stage réalisé par Moadh Kamel au Lycée réalisé en décembre 2026. Il a été réalisé en deux temps :
1. récupération des fichiers videos rendus volontairement illisibles par le concepteur de la solution matérielle afin de pouvoir les exploiter de différentes manière (notamment des cours de SVT)
2. modification complète de la caméra (avec un firmware libre) afin de l'affranchir de l'écosystème propriétaire imposé

### Récupération et conversion vidéo

![Proprietaire](./Images/image_pc_erreur.jpg)

Nous avons travaillé sur une caméra **SAILU BF002** afin de récupérer les enregistrements présents sur sa carte SD.

L'analyse a porté sur plus de **500 Go de données**, dont une grande partie des enregistrements ne contenait pas d'oiseaux filmés (la vaste majorité contenait des faux-positifs - mouvements d'arbres, élèves passant au loin, employé remplissant la mangeoire, ...).

![Faux positif](./Images/faux_positif.jpg)

Nous avons notamment :
- Identifié le format propriétaire `.media`.
- Analysé la structure des fichiers vidéo.
- Identifié le codec H.265 (HEVC).
- Développé un programme Python utilisant FFmpeg pour convertir automatiquement les vidéos en MP4.
- Automatisé la recherche des fichiers dans les sous-dossiers et la centralisation des conversions.

### Intelligence artificielle locale

Nous avons utilisé **Qwen 3.8 27B**, exécuté localement avec LM Studio Bionic, pour nous assister dans l'analyse des enregistrements et l'identification des séquences présentant un intérêt pour l'observation des oiseaux.

Cette utilisation privilégie les modèles locaux et la maîtrise de nos données.

![Qwen](./Images/qwen_image.jpg)

## Problématiques rencontrées

Le travail sur les enregistrements et leur traitement a nécessité de résoudre plusieurs problèmes techniques :

- **Format vidéo propriétaire :** les fichiers `.media` n'étaient pas directement lisibles. Nous avons dû analyser leur structure et identifier leur encodage.
- **En-tête spécifique :** la présence d'un en-tête propre à la caméra nécessitait une adaptation du traitement des fichiers avant leur conversion.
- **Volume de données important :** plus de 500 Go d'enregistrements à parcourir et à trier, avec beaucoup de séquences inutilisables.
- **Fichiers et chemins :** gestion des sous-dossiers, des noms de fichiers et des formats de données lors de l'automatisation.
- **Compatibilité des outils :** adaptation des scripts FFmpeg et AWK pour résoudre des problèmes de formats CSV, de fins de ligne et de nommage des fichiers.
- **Gestion de la mémoire :** adaptation du traitement des transitions vidéo pour éviter une consommation excessive de RAM.

## Technologies utilisées

- **Python** — Automatisation et traitement des fichiers.
- **FFmpeg / FFprobe** — Analyse et conversion vidéo.
- **AWK** — Traitement et sélection des données.
- **LM Studio Bionic** — Exécution locale de modèles IA.
- **Qwen 3.8 27B** — Modèle d'intelligence artificielle.
- **H.265 / HEVC** — Codec vidéo d'origine.


## Caméra Sanilu BF002

Dans le cadre du projet Uncaged, le matériel étudié est une caméra connectée destinée à l’observation des oiseaux, commercialisée par la marque suisse Sanilu. Conçue pour être intégrée à une mangeoire, elle dispose d’une alimentation autonome sur batterie, d’une connexion Wi-Fi, d’un système de détection de mouvement et d’un dispositif de vision nocturne. Son fonctionnement repose sur un environnement logiciel propriétaire associé à l’application Bird Lover.

![Carte mère](./Images/carte_mere.jpg)

### Identification du matériel

| Caractéristique | Référence |
|---|---|
| Marque commerciale | Sanilu |
| Modèle | BF002 |
| Référence commerciale | 3278 |
| Fabricant déclaré FCC | Guangdong Pine Lake Technology Co., Ltd. |
| Modèle OEM d’origine | Fuwei Global EC-20 |
| FCC ID | `2A5LX-BF002` |
| FCC ID d’origine | `2A297EC-20` |
| Certification canadienne | `30362-BF002` |
| Pays de fabrication | Chine |

### Caractéristiques techniques

| Caractéristique | Spécification |
|---|---|
| Résolution vidéo | Full HD – 1920 × 1080 pixels |
| Résolution du capteur | 2 mégapixels |
| Champ de vision | 130° |
| Vision nocturne | 6 LED infrarouges |
| Détection de mouvement | Capteur infrarouge passif (PIR) |
| Détection de luminosité | Oui |
| Audio | Microphone et haut-parleur intégrés |
| Connectivité | Wi-Fi 2,4 GHz |
| Stockage local | Carte microSD |
| Batterie | Lithium-ion – 5 200 mAh |
| Alimentation | 5 V – 2 A |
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
| Codec vidéo présumé | H.265 / HEVC |
| Accès RTSP | Non documenté |
| Accès ONVIF | Non documenté |
| Communication USB | Aucun périphérique détecté lors des essais |
| Firmware alternatif envisagé | OpenIPC / Thingino |

**État des investigations :** les références exactes du processeur, du capteur CMOS, du chipset Wi-Fi et de la mémoire flash restent à confirmer par l’analyse du circuit imprimé. Les caractéristiques commerciales et les hypothèses matérielles ne constituent pas toutes des mesures vérifiées sur l’exemplaire étudié.

