PROJET : LINKEDIN PROFILER ENRICHMENT
=====================================================

DESCRIPTION
-----------
Ce projet automatise l'enrichissement de fichiers de prospection Excel. Il parcourt une liste de contacts (Nom/Prénom) et utilise l'API SerpApi pour identifier et extraire l'URL exacte de leur profil LinkedIn via des requêtes Google ciblées.


FONCTIONNALITES
---------------
* Recherche Ciblée : Utilise l'opérateur "site:linkedin.com/in" pour garantir que les résultats pointent uniquement vers des profils personnels.
* Sécurité & Environnement : Gestion des accès via un fichier .env pour protéger vos jetons d'API.
* Robustesse des Données : Sauvegarde automatique du fichier Excel toutes les 5 requêtes pour éviter toute perte en cas d'interruption.
* Monitoring : Barre de progression dynamique avec tqdm pour suivre l'avancement en temps réel.
* Nettoyage Intelligent : Ignorance automatique des lignes déjà remplies ou des données manquantes (NaN).


STACK TECHNIQUE
---------------
* Langage : Python 3.9+
* APIs :
  - SerpApi (Moteur de recherche Google)
* Bibliothèques principales : 
  - pandas & openpyxl (Manipulation Excel)
  - requests (Appels API)
  - tqdm (Interface utilisateur/Progression)
  - python-dotenv (Gestion de la configuration)


INSTALLATION
------------

1. Cloner le projet :
   git clone https://github.com/votre-pseudo/linkedin-profiler.git

2. Installer les dépendances :
   Ouvrez votre terminal et lancez la commande suivante :
   pip install pandas requests tqdm python-dotenv openpyxl

3. Configuration des Clés API :
   Créez un fichier nommé ".env" à la racine du projet et ajoutez vos informations :
   
   SERPAPI_API_KEY="votre_clé_serpapi_ici"
   INPUT_FILE_PATH="fichier.xlsx"


UTILISATION
-----------
Pour lancer l'enrichissement, exécutez simplement le script principal :

> python main.py

Le processus :
1. Le script vérifie la présence de votre clé API et du fichier Excel.
2. Il scanne le fichier et identifie les profils sans URL LinkedIn.
3. Il effectue la recherche Google pour chaque contact trouvé.
4. Il met à jour le fichier Excel au fur et à mesure.
5. Un message de confirmation s'affiche une fois le fichier totalement enrichi.
