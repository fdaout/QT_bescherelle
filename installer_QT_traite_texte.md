# Guide d'Installation de "Mon Bescherelle"

Ce document vous guidera pas à pas pour installer et lancer l'application de correction et de traduction sur votre ordinateur, que vous utilisiez Windows ou Linux. Aucune compétence en programmation n'est requise, suivez simplement les étapes !

## Étape 0 : Les Prérequis

Avant de commencer, vous devez installer deux logiciels gratuits sur votre ordinateur.

### 1. Installer Conda

Conda est un outil qui va nous créer un environnement isolé pour notre application, afin de ne pas créer de conflit avec d'autres programmes Python sur votre système.

-   Rendez-vous sur la page de **Miniconda** : [https://docs.conda.io/projects/miniconda/en/latest/](https://docs.conda.io/projects/miniconda/en/latest/)
-   Téléchargez et installez la dernière version pour votre système (Windows ou Linux).
-   Acceptez les options par défaut pendant l'installation.

### 2. Installer Ollama et le Modèle de Langage

Ollama est le moteur qui fera tourner l'intelligence artificielle de correction et de traduction directement sur votre ordinateur, sans envoyer vos données sur internet.

-   **Installer Ollama** :
    -   Rendez-vous sur le site officiel d'Ollama : [https://ollama.com/](https://ollama.com/)
    -   Téléchargez et installez le logiciel pour votre système.

-   **Télécharger le modèle** :
    -   Une fois Ollama installé, ouvrez une fenêtre de terminal :
        -   **Sur Windows** : Cherchez `cmd` ou `Terminal` dans le menu Démarrer.
        -   **Sur Linux** : Cherchez `Terminal` dans vos applications (ou pressez `Ctrl+Alt+T`).
    -   Dans cette fenêtre, tapez la commande suivante et appuyez sur `Entrée` :
        ```bash
        ollama pull gemma3n:e4b
        ```
    -   Patientez pendant le téléchargement. Une fois terminé, vous pouvez fermer cette fenêtre. Ollama doit rester en cours d'exécution en arrière-plan (une icône est généralement visible dans la barre des tâches).

## Étape 1 : Préparer le Dossier de l'Application

1.  Créez un dossier à un endroit facile d'accès. Par exemple, sur votre Bureau. Nommez-le `MonCorrecteur`.
2.  Téléchargez le fichier du programme : `QT_traite_texte.py`.
3.  Placez ce fichier `QT_traite_texte.py` à l'intérieur du dossier `MonCorrecteur` que vous venez de créer.

## Étape 2 : Installation des Dépendances Python

C'est ici que nous allons utiliser Conda pour installer tout ce dont le programme a besoin pour fonctionner.

1.  **Ouvrir le terminal Conda** :
    -   **Sur Windows** : Allez dans le menu Démarrer et cherchez `Anaconda Prompt`. Lancez-le.
    -   **Sur Linux** : Ouvrez un terminal normal.

2.  **Créer l'environnement** :
    -   Copiez-collez la commande suivante dans le terminal et appuyez sur `Entrée`. Cela va créer un environnement nommé `ia` avec Python.
        ```bash
        conda create --name ia python=3.11
        ```
    -   Le terminal va vous poser une question `(y/n)`. Tapez `y` et appuyez sur `Entrée`.

3.  **Activer l'environnement** :
    -   Maintenant, tapez la commande suivante pour "entrer" dans cet environnement. Vous devez faire cela chaque fois que vous voudrez lancer l'application.
        ```bash
        conda activate ia
        ```
    -   Vous devriez voir `(ia)` apparaître au début de la ligne de commande, confirmant que vous êtes dans le bon environnement.

4.  **Aller dans le dossier de l'application** :
    -   Utilisez la commande `cd` (change directory) pour vous déplacer jusqu'à votre dossier `MonCorrecteur`.
    -   **Exemple pour Windows** (si le dossier est sur votre Bureau) :
        ```bash
        cd Desktop/MonCorrecteur
        ```
    -   **Exemple pour Linux** (si le dossier est dans vos Documents) :
        ```bash
        cd Documents/MonCorrecteur
        ```
    -   *Astuce : vous pouvez taper `cd`, faire un espace, puis glisser-déposer le dossier directement dans la fenêtre du terminal pour copier son chemin.*

5.  **Installer les bibliothèques Python** :
    -   Une fois dans le bon dossier et avec l'environnement activé, copiez-collez la commande suivante et appuyez sur `Entrée`. Cela installera PyQt6 et LangChain.
        ```bash
        pip install PyQt6 langchain langchain_core langchain_ollama
        ```
    -   Patientez pendant que l'installation se termine.

L'installation est maintenant terminée !

## Étape 3 : Lancer l'Application "Mon Bescherelle"

Chaque fois que vous voudrez utiliser le programme, suivez ces étapes simples :

1.  Assurez-vous que l'application **Ollama est bien lancée** sur votre ordinateur.
2.  Ouvrez le terminal (`Anaconda Prompt` sur Windows, `Terminal` sur Linux).
3.  Activez l'environnement :
    ```bash
    conda activate ia
    ```
4.  Naviguez jusqu'au dossier du programme (par exemple, `cd Desktop/MonCorrecteur`).
5.  Lancez le script Python avec la commande :
    ```bash
    python QT_traite_texte.py
    ```

La fenêtre de l'application devrait maintenant s'ouvrir. Vous pouvez commencer à l'utiliser ! Pour quitter, fermez simplement la fenêtre.
