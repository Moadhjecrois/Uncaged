# Uncaged

**Projet d'ingénierie inversée appliquée au projet PIAF (Projet d'Intelligence Artificielle appliquée à la Faune).**

*Notre matériel – Notre code – Notre liberté.*

![Logo](./Images/uncaged.jpg)

## Présentation du projet

Uncaged est un projet d'ingénierie inversée visant à reprendre le contrôle de caméras connectées, en s'affranchissant des logiciels propriétaires et des services cloud imposés par les fabricants.

Réalisé dans le cadre d'un projet pédagogique avec un élève de Bac Pro CIEL (Cybersécurité, Informatique et réseaux, Électronique), il repose sur l'analyse matérielle et logicielle d'équipements dédiés à l'observation de la faune.

## Travaux réalisés

### Récupération et conversion vidéo

Nous avons travaillé sur une caméra **SAILU WBF01** afin de récupérer les enregistrements présents sur sa carte SD.

L'analyse a porté sur plus de **500 Go de données**, dont une grande partie des enregistrements ne contenait pas d'oiseaux réellement filmés.

Nous avons notamment :
- Identifié le format propriétaire `.media`.
- Analysé la structure des fichiers vidéo.
- Identifié le codec H.265 (HEVC).
- Développé un programme Python utilisant FFmpeg pour convertir automatiquement les vidéos en MP4.
- Automatisé la recherche des fichiers dans les sous-dossiers et la centralisation des conversions.

### Intelligence artificielle locale

Nous avons utilisé **Qwen 3.8 27B**, exécuté localement avec LM Studio Bionic, pour nous assister dans l'analyse des enregistrements et l'identification des séquences présentant un intérêt pour l'observation des oiseaux.

Cette utilisation privilégie les modèles locaux et la maîtrise de nos données.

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

## Équipe du projet

- **Matthieu Farcot** — Développeur senior et responsable du projet, Lycée Louis de Cormontaigne, Metz.
- **Moadh Kamel** — Développeur junior, élève de première Bac Pro CIEL, Lycée Louis de Cormontaigne, Metz.

---

*Uncaged — Notre matériel. Notre code. Notre liberté.*
