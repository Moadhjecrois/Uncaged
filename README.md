# Uncaged

Projet d'Ingénierie Inversée appliquée au projet PIAF (Projet d'Intelligence Artificielle appliquée à la Faune).

Notre matériel – Notre code – Notre liberté.

![Logo](./Images/uncaged.jpg)

## Objectif du projet

Projet d’ingénierie inversée appliquée au projet PIAF (Projet d’Intelligence Artificielle appliquée à la Faune), Uncaged vise à reprendre le contrôle de caméras connectées en s’affranchissant des logiciels propriétaires et des services cloud imposés par les fabricants. Mené avec un élève de Bac Pro CIEL (Cybersécurité, Informatique et réseaux, Électronique), ce projet pédagogique s’appuie sur l’exploration matérielle, l’analyse des firmwares et le développement de solutions 100 % libres. Il permet de mobiliser des compétences en électronique, en programmation embarquée et en cybersécurité, tout en promouvant la liberté numérique, le partage des connaissances et l’indépendance technologique.

## Equipe du projet
- Matthieu Farcot — Développeur senior et responsable du projet, Lycée Louis de Cormontaigne, Metz
- Moadh Kamel — Développeur junior, Élève de première Bac Pro CIEL, Lycée Louis de Cormontaigne, Metz

## Caméra Sanilu BF002

Dans le cadre du projet Uncaged, le matériel étudié est une caméra connectée destinée à l’observation des oiseaux, commercialisée par la marque suisse Sanilu. Conçue pour être intégrée à une mangeoire, elle dispose d’une alimentation autonome sur batterie, d’une connexion Wi-Fi, d’un système de détection de mouvement et d’un dispositif de vision nocturne. Son fonctionnement repose sur un environnement logiciel propriétaire associé à l’application Bird Lover.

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

> **État des investigations :** les références exactes du processeur, du capteur CMOS, du chipset Wi-Fi et de la mémoire flash restent à confirmer par l’analyse du circuit imprimé. Les caractéristiques commerciales et les hypothèses matérielles ne constituent pas toutes des mesures vérifiées sur l’exemplaire étudié.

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
