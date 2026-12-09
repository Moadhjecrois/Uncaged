<p align="center">
  <img src="./Images/uncaged.jpg" alt="Logo Uncaged" width="440">
</p>

<p align="center">
  <a href="https://www.gnu.org/licenses/agpl-3.0"><img src="https://img.shields.io/badge/License-AGPL%20v3-blue.svg" alt="License: AGPL v3"></a>
  <img src="https://img.shields.io/badge/Python-Automatisation-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/FFmpeg-Video%20Processing-007808?logo=ffmpeg&logoColor=white" alt="FFmpeg">
  <img src="https://img.shields.io/badge/AI-Local-8B5CF6" alt="AI Local">
  <img src="https://img.shields.io/badge/Project-Research-orange" alt="Status: Research">
  <img src="https://img.shields.io/badge/Reverse--Engineering-Hardware%20%26%20Firmware-orange" alt="Reverse Engineering">
</p>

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
| IA utilisée (traitement vidéos, ...) | Qwen 3.8 27B |

<img src="./Images/logo_bird_lover.jpg" alt="Visuel Bird Lover" width="380">

---

## Chapitre 1 — Analyse des fichiers `.media` et traitement vidéo

Les séquences enregistrées par la caméra **Sanilu BF002** sont stockées au format propriétaire `.media`, ce qui complique leur lecture directe et leur exploitation automatisée sur plus de **500 Go** de données.

* **Fichiers bruts (`.media`) :** observation et classement des fichiers générés par la caméra afin d'identifier leur structure et le flux vidéo encapsulé (`exemple_fichiers_media_bruts.jpg`).
* **Défis et erreurs rencontrées :** lors des premiers tests de traitement sur poste, plusieurs erreurs et blocages ont dû être diagnostiqués avant d'obtenir un pipeline fiable (`image_pc_erreur.jpg`).
* **Conversion vers MP4 (H.265 / HEVC) :** identification du codec vidéo **H.265 / HEVC** puis mise en place d'une automatisation en **Python** et **FFmpeg** pour convertir les fichiers bruts en **MP4** exploitables (`app_converter_sailu_image.jpg`).

<img src="./Images/exemple_fichiers_media_bruts.jpg" alt="Exemple de fichiers .media bruts" width="420">
<img src="./Images/image_pc_erreur.jpg" alt="Erreur rencontrée sur PC lors du traitement" width="420">
<img src="./Images/app_converter_sailu_image.jpg" alt="Outil de conversion des vidéos Sanilu" width="420">

---

## Chapitre 2 — Analyse par IA et gestion des détections

Une fois les vidéos converties et prêtes à être exploitées, le projet intègre l'analyse par intelligence artificielle locale (**Qwen 3.8 27B**) pour comprendre le contenu des images et filtrer les détections :

* **Analyse visuelle avec Qwen :** exploitation du modèle sur des captures et séquences d'oiseaux afin d'analyser ce qui apparaît devant la caméra (`qwen_image.jpg`, `qwen_analyse_oiseau.jpg`).
* **Tri des faux positifs :** identification des déclenchements inutiles (mouvements sans oiseau, reflets, variations de lumière ou d'environnement) afin d'améliorer la pertinence des résultats (`faux_positif.jpg`).

<img src="./Images/qwen_image.jpg" alt="Analyse d'image avec Qwen" width="420">
<img src="./Images/qwen_analyse_oiseau.jpg" alt="Analyse d'oiseau avec Qwen" width="420">
<img src="./Images/faux_positif.jpg" alt="Exemple de faux positif" width="420">

---

## Chapitre 3 — Parcours applicatif et tutoriel pas à pas

Afin de faciliter la prise en main et de rendre les traitements reproductibles, l'utilisation de l'application a été documentée étape par étape :

1. **Démarrage et prise en main (`tuto_app_01.jpg`, `tuto_app_02.jpg`) :** lancement de l'interface et préparation du travail.
2. **Configuration et sélection (`tuto_app_03.png`, `tuto_app_04.jpg`, `tuto_app_04.png`) :** choix des paramètres et des sources à traiter.
3. **Exécution et rendu final (`tuto_app_05.jpg`, `tuto_app_06.jpg`, `tuto_app_final.jpg`) :** suivi du traitement jusqu'à l'obtention du résultat final.

<img src="./Images/tuto_app_01.jpg" alt="Tutoriel étape 1" width="320">
<img src="./Images/tuto_app_02.jpg" alt="Tutoriel étape 2" width="320">
<img src="./Images/tuto_app_03.png" alt="Tutoriel étape 3" width="320">
<img src="./Images/tuto_app_04.jpg" alt="Tutoriel étape 4" width="320">
<img src="./Images/tuto_app_04.png" alt="Tutoriel étape 4 PNG" width="320">
<img src="./Images/tuto_app_05.jpg" alt="Tutoriel étape 5" width="320">
<img src="./Images/tuto_app_06.jpg" alt="Tutoriel étape 6" width="320">
<img src="./Images/tuto_app_final.jpg" alt="Résultat final du tutoriel" width="320">

---

## Chapitre 4 — Démontage matériel et carte mère

Pour dépasser les limites logicielles et comprendre comment fonctionne réellement la caméra, nous avons démonté le boîtier et cartographié la carte mère :

* **Observation et repérage initial (`carte_mere.jpg`, `diag_carte_mere.jpg`) :** examen physique du circuit imprimé et premier repérage des zones fonctionnelles.
* **Plan face alimentation & connectique (`carte_mere_01.jpeg`) :** identification des marquages (`NX-202207-V1.0.7`), de l'alimentation USB-C et batterie (`BAT`), des rails/points de mesure (`WIFI_3V3`, `CPU_3V3`, `CPU_VCC`, `PIR_3V3`) et des connecteurs (`SPK`, `MIC`).
* **Plan face capteur & processeur (`carte_mere_02.jpeg`) :** localisation du **SoC Ingenic T31**, de la **mémoire Flash SPI** contenant le firmware, du lecteur **MicroSD**, des connecteurs (`W_LED`, `CUT`) et des zones de test/débogage.

<img src="./Images/carte_mere.jpg" alt="Vue de la carte mère" width="420">
<img src="./Images/diag_carte_mere.jpg" alt="Diagramme de la carte mère" width="420">
<img src="./Images/carte_mere_01.jpeg" alt="Plan annoté carte mère face 1" width="420">
<img src="./Images/carte_mere_02.jpeg" alt="Plan annoté carte mère face 2" width="420">

---

## Chapitre 5 — Outillage utilisé pour lire et flascher la mémoire

Pour accéder à la mémoire de la carte (lecture du firmware, sauvegarde ou flashage), nous utilisons un ensemble d'outils et d'adaptateurs dédiés :

* **Pince de test SOIC8 / SOP8 (`pince.jpeg`) :** se clipse directement sur une puce mémoire CMS sans avoir à la dessouder de la carte mère, en alignant bien le fil repère de la **broche 1 / CS** avec le repère de la puce.
* **Support de test SOP16 / SOIC16 `OTS-16-03` (`support_teste.jpeg`) :** support à pression permettant de maintenir solidement un composant mémoire CMS (150–300 mil) pendant les opérations de lecture ou d'écriture.
* **Adaptateur avec support ZIF bleu (`adap_support.jpeg`) :** permet d'insérer, verrouiller et adapter des boîtiers/composants facilement vers un raccordement compatible programmateur.
* **Adaptateur PCB double rangée 2×4 broches (`adap_bcb_4_broche.jpeg`) :** carte d'interface servant à raccorder une nappe ou une pince 8 broches vers un support ou un programmateur.

<img src="./Images/pince.jpeg" alt="Pince de test SOIC8/SOP8" width="380">
<img src="./Images/support_teste.jpeg" alt="Support de test OTS-16-03" width="380">
<img src="./Images/adap_support.jpeg" alt="Adaptateur avec support ZIF bleu" width="380">
<img src="./Images/adap_bcb_4_broche.jpeg" alt="Adaptateur PCB 2x4 broches" width="380">

> **Précaution importante :** toujours couper l'alimentation de la carte mère (batterie débranchée et câble USB-C retiré) avant de brancher une pince ou un adaptateur sur la mémoire Flash SPI, afin d'éviter toute alimentation parasite ou court-circuit.

---

## Crédits & Licence

### Équipe du projet

* **Matthieu Farcot** — Développeur senior et responsable du projet — *Lycée Louis de Cormontaigne – Metz*
* **Moadh Kamel** — Développeur junior, élève de première Bac Pro CIEL — *Lycée Louis de Cormontaigne – Metz*

### Informations légales

| Champ | Détail |
|:---|:---|
| **Année** | 2026 |
| **Licence** | GNU Affero General Public License v3.0 (`AGPL-3.0-only`) |
| **Identifiant SPDX** | `SPDX-License-Identifier: AGPL-3.0-only` |
