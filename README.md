# Mon Bescherelle - Correcteur et Traducteur de Texte avec IA Locale

"Mon Bescherelle" est une application de bureau simple et puissante qui vous aide à améliorer vos écrits. Elle offre des fonctionnalités de correction orthographique et grammaticale ainsi que de la traduction (Français <-> Anglais), le tout en utilisant un modèle de langage (LLM) qui s'exécute localement sur votre machine grâce à Ollama.

Ce projet a été développé avec l'assistance de l'intelligence artificielle **Google Gemini CLI**.

## 🚀 Fonctionnalités

-   **Correction de Texte** : Corrige l'orthographe, la grammaire, la syntaxe et le style de vos textes en français.
-   **Traduction Bidirectionnelle** :
    -   Traduisez vos textes du français vers l'anglais.
    -   Traduisez des textes de n'importe quelle langue vers le français.
-   **Traitement Local et Privé** : Toutes les opérations sont effectuées sur votre ordinateur. Vos textes ne sont jamais envoyés sur des serveurs externes, garantissant une confidentialité totale.
-   **Interface Simple** : Une interface claire avec deux panneaux : un pour votre texte original et un pour le résultat traité.
-   **Thème Sombre** : Une interface agréable pour les yeux, conçue pour le confort visuel.

## ✨ Pourquoi ce projet ?

Ce projet a été créé pour offrir une alternative gratuite, open-source et respectueuse de la vie privée aux outils de correction et de traduction en ligne. En s'appuyant sur des modèles de langage locaux comme `gemma3n:e4b` via Ollama, il permet à quiconque de bénéficier de la puissance de l'IA sans compromettre la confidentialité de ses données.

C'est un outil parfait pour les étudiants, les rédacteurs, ou toute personne souhaitant améliorer la qualité de ses écrits en toute sérénité.

## 🛠️ Prise en Main (Installation)

Pour utiliser "Mon Bescherelle", vous devez installer quelques prérequis.

### Prérequis

1.  **Conda** : Pour gérer l'environnement Python de l'application.
    -   [Télécharger et installer Miniconda](https://docs.conda.io/projects/miniconda/en/latest/)

2.  **Ollama et un modèle de langage** : Pour faire fonctionner l'IA localement.
    -   [Télécharger et installer Ollama](https://ollama.com/)
    -   Après l'installation d'Ollama, ouvrez un terminal et exécutez cette commande pour télécharger le modèle nécessaire :
        ```bash
        ollama pull gemma3n:e4b
        ```

### Installation de l'application

1.  **Clonez ou téléchargez ce dépôt** sur votre machine.

2.  **Créez l'environnement Conda** :
    ```bash
    conda create --name ia python=3.11
    conda activate ia
    ```

3.  **Installez les dépendances Python** :
    Naviguez dans le dossier du projet et exécutez :
    ```bash
    pip install PyQt6 langchain langchain_core langchain_ollama
    ```

## ▶️ Utilisation

1.  Assurez-vous que l'application **Ollama est en cours d'exécution** en arrière-plan sur votre ordinateur.

2.  Activez l'environnement Conda dans votre terminal :
    ```bash
    conda activate ia
    ```

3.  Lancez l'application en exécutant le script principal :
    ```bash
    python QT_traite_texte.py
    ```

4.  Saisissez votre texte dans le panneau "Texte Original", puis cliquez sur l'une des actions : "Lancer la Correction", "Traduire en Anglais" ou "Traduire en Français". Le résultat apparaîtra dans le panneau "Résultat".

Pour les utilisateurs d'Ubuntu, un guide est disponible pour créer un lanceur de bureau : `installe_lanceur_ubuntu.md`.

## 🤝 Contribution

Les contributions sont les bienvenues ! Si vous souhaitez améliorer ce projet, n'hésitez pas à forker le dépôt, à créer une branche et à soumettre une Pull Request.

---

*Ce README a été généré avec l'aide de l'outil Gemini CLI.*
