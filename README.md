# 🧬 Big Data Portfolio: NLP, Medical Database & Genomic Prevention

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![SQL](https://img.shields.io/badge/Database-PostgreSQL-336791?style=for-the-badge&logo=postgresql&logoColor=white)
![Hugging Face](https://img.shields.io/badge/NLP-Transformers-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)
![Bioinformatics](https://img.shields.io/badge/Bioinformatics-Genomics-green?style=for-the-badge&logo=dna&logoColor=white)

## 📖 Vue d'ensemble

Ce portfolio regroupe **trois projets d'ingénierie de la donnée** distincts, allant de l'automatisation de flux d'actualités à l'analyse biomédicale avancée. Chaque module traite une problématique spécifique du Big Data : le volume (RSS), la véracité (Diagnostic Médical) et la complexité (Génomique).

---

## 1️⃣ Projet NLP : Pipeline d'Automatisation RSS
**Le Défi :** Construire un système capable d'ingérer, nettoyer et classer automatiquement des flux d'informations en continu.

* **Architecture Data Engineering :**
    * **Collecte Automatisée :** Le script `rss_automation.py` agit comme un *daemon* (service d'arrière-plan). Il surveille les flux RSS et télécharge les nouveaux articles en temps réel.
    * **Persistance des Données :** Le notebook `rss_configuration.ipynb` initialise la structure de la base de données relationnelle pour stocker les articles de manière structurée.
* **Intelligence Artificielle (3 niveaux) :**
    * **Clustering (Non-supervisé) :** `rss_clustering.ipynb` regroupe les articles par similarité sémantique pour détecter des tendances émergentes sans étiquettes préalables.
    * **Classification (Supervisée) :** `rss_model.ipynb` utilise des algorithmes classiques (SVM/Naive Bayes) nettoyés via `stopwords.txt` pour catégoriser les news.
    * **Zero-Shot Learning :** `rss_zero-shotclassification.ipynb` déploie des modèles **Transformers** pour classer le texte dans des catégories inédites sans réentraînement.

## 2️⃣ Projet Clinique : Gestion de Base de Données Cancer du Sein
**Le Défi :** Fiabiliser le diagnostic médical en connectant l'analyse de données à une base clinique robuste.

* **Gestion de Base de Données (SQL) :** Le fichier `ds_configuration.ipynb` ne fait pas qu'analyser ; il configure la connexion sécurisée à la base de données patients. C'est la brique "Infrastructure" qui permet aux data scientists d'accéder aux données brutes.
* **Modélisation Diagnostique :** Le notebook `breast_model.ipynb` se connecte à cette base pour entraîner un modèle de classification binaire (Bénin/Malin). L'objectif est de maximiser le **Rappel** (ne jamais rater un cas malin).

## 3️⃣ Projet Génomique : Prévention & Analyse Haute Dimension
**Le Défi :** Traiter des données où le nombre de variables (gènes) dépasse massivement le nombre d'échantillons (patients).

* **Analyse Prédictive :** `genes_predictive_analysis.ipynb` applique des techniques de réduction de dimensionnalité (PCA, Sélection de Features) pour isoler les biomarqueurs génétiques responsables du cancer. C'est une approche préventive basée sur l'ADN plutôt que sur les symptômes visibles.

---

## 🛠️ Guide de Test et de Reproduction

Pour tester ce projet sur votre machine locale, vous devez suivre strictement cet ordre d'exécution car les scripts sont interdépendants (Base de données -> Ingestion -> Analyse).

### Pré-requis
* **Python 3.8+**
* **PostgreSQL** installé et lancé localement.
* Bibliothèques : `pandas`, `sqlalchemy`, `psycopg2`, `transformers`, `scikit-learn`, `schedule`, `feedparser`.

### Étape 1 : Initialisation de l'Infrastructure (Database)
Avant de lancer quoi que ce soit, il faut préparer le stockage des données.
1.  Ouvrez `rss_configuration.ipynb` et `ds_configuration.ipynb`.
2.  **Important :** Modifiez la chaîne de connexion SQL (host, user, password) pour qu'elle corresponde à votre instance PostgreSQL locale.
3.  Exécutez toutes les cellules de ces deux notebooks. Cela va créer les tables nécessaires dans votre base de données.

### Étape 2 : Lancement du Pipeline RSS (Test du Data Engineering)
Une fois la base prête, lancez le robot de collecte.
1.  Ouvrez un terminal dans le dossier du projet.
2.  Lancez la commande :
    ```bash
    python rss_automation.py
    ```
3.  **Vérification :** Laissez tourner le script quelques minutes. Vous devriez voir des logs indiquant la récupération d'articles. Vous pouvez vérifier dans votre outil SQL (ex: pgAdmin) que la table des articles se remplit.

### Étape 3 : Exécution des Analyses (Test de la Data Science)
Maintenant que les données sont là, vous pouvez tester les modèles.
* **Pour le NLP :** Ouvrez `rss_zero-shotclassification.ipynb`. Exécutez le notebook pour voir le modèle classer les articles fraîchement récupérés dans la base de données.
* **Pour le Médical :** Ouvrez `breast_model.ipynb`. Assurez-vous que la connexion (établie à l'étape 1 via `ds_configuration`) est active, puis lancez l'entraînement pour voir les métriques de performance du modèle.
* **Pour la Génomique :** Lancez directement `genes_predictive_analysis.ipynb` qui est autonome (travaille sur fichier dataset ou via sa propre config).

---
*Projets réalisés dans le cadre du cursus Big Data & IA.*



## 🇬🇧 English Summary

**Project:** Big Data Portfolio: RSS Pipeline, Medical Database & Genomic Prevention

**Overview:** A comprehensive portfolio featuring three distinct engineering projects: an automated news aggregation system, a clinical database management system for breast cancer diagnosis, and a high-dimensional genomic analysis for cancer prevention.

**Key Components:**

1.  **RSS NLP Pipeline (Data Engineering & AI):**
    * **Automation:** `rss_automation.py` runs as a background daemon to fetch and store feeds in real-time.
    * **Advanced NLP:** Implements Supervised Classification, Unsupervised Clustering (`rss_clustering.ipynb`), and Zero-Shot Learning using **Transformers** (`rss_zero-shotclassification.ipynb`).

2.  **Clinical Database & Diagnosis (Medical IT):**
    * **Database Management:** Secure SQL connection and configuration via `ds_configuration.ipynb`.
    * **Diagnostic Model:** A classification model (`breast_model.ipynb`) optimized for **Recall** to minimize false negatives in breast cancer detection.

3.  **Genomic Prevention (Bioinformatics):**
    * **High-Dimensional Analysis:** Processing complex genomic datasets where features (genes) outnumber samples, using dimensionality reduction to identify predictive biomarkers (`genes_predictive_analysis.ipynb`).

**Tech Stack:** Python, PostgreSQL, Hugging Face Transformers, Scikit-Learn, Automation Scripts.
