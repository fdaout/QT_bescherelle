# Guide pour Créer un Lanceur d'Application sur Ubuntu 24.04

Ce guide explique comment créer une icône de lancement pour l'application "Mon Bescherelle" (`QT_traite_texte.py`) afin qu'elle apparaisse dans votre liste d'applications, comme n'importe quel autre logiciel.

## Prérequis

1.  Le script `lanceur_QT_traite_texte.sh` doit exister dans votre dossier `/home/user/QT_bescherelle/`.
2.  Vous devez avoir une icône. Ce guide suppose qu'elle se nomme `icons8-correcteur-orthographique-80.png` et qu'elle se trouve aussi dans le dossier `/home/user/QT_bescherelle/`.

---

### Étape 1 : Rendre le script de lancement exécutable

Pour que le système puisse exécuter notre script `lanceur_QT_traite_texte.sh`, nous devons lui en donner la permission. 

Ouvrez un terminal (vous pouvez le trouver dans vos applications ou utiliser le raccourci `Ctrl+Alt+T`) et entrez la commande suivante :

```bash
chmod +x /home/user/QT_bescherelle/lanceur_QT_traite_texte.sh
```

Cette commande ne produit aucun message si elle réussit.

### Étape 2 : Placer l'icône au bon endroit

**Remarque préliminaire**

Pour trouver des icônes, plusieurs sites sont disponibles :

* Icons8 : Offre des milliers d’icônes gratuites, parfaites pour Linux, en PNG ou SVG.
* Flaticon : Propose une vaste bibliothèque d’icônes vectorielles (SVG, PNG, etc.), dont beaucoup sur le thème Linux ou génériques pour les applications.

Une méthode pour mettre un fond blanc à votre icône :

* Utilisez la ligne de commande avec ImageMagick (sudo apt install imagemagick) :

```bash
convert icone_originale.png -background white -alpha remove -alpha off icone_fond_blanc.png
```

**Mise en place**

Ubuntu recherche les icônes d'application dans des dossiers spécifiques. Nous allons placer la nôtre dans le dossier d'icônes de votre profil utilisateur.

1.  **Créez le dossier de destination** s'il n'existe pas déjà. La commande `-p` évite de créer une erreur si le dossier existe.

    ```bash
    mkdir -p ~/.local/share/icons/
    ```

2.  **Copiez votre icône** dans ce dossier.

    ```bash
    cp /home/user/QT_bescherelle/icons8-correcteur-orthographique-80.png ~/.local/share/icons/
    ```

### Étape 3 : Créer le fichier de lanceur `.desktop`

C'est ce fichier qui définit le nom, l'icône et la commande à exécuter pour votre application.

1.  **Ouvrez un éditeur de texte** pour créer le fichier de configuration du lanceur. Nous allons l'appeler `mon-bescherelle.desktop`. Vous pouvez utiliser `gedit` (graphique) ou `nano` (dans le terminal).

    ```bash
    gedit ~/.local/share/applications/mon-bescherelle.desktop
    ```

2.  **Copiez et collez le contenu suivant** dans l'éditeur de texte qui s'est ouvert :

    ```ini
    [Desktop Entry]
    Version=1.0
    Name=Mon Bescherelle
    Comment=Correcteur et traducteur de texte utilisant un LLM local
    
    # Chemin vers le script que nous avons rendu exécutable
    Exec=/home/user/QT_bescherelle/lanceur_QT_traite_texte.sh
    
    # Nom de l'icône (sans le chemin complet ni l'extension .png)
    Icon=icons8-correcteur-orthographique-80
    
    # Indique si l'application doit se lancer dans un terminal
    Terminal=false
    
    # Type d'entrée
    Type=Application
    
    # Catégories dans lesquelles l'application peut apparaître
    Categories=Utility;TextEditor;Office;
    ```

3.  **Enregistrez le fichier** et fermez l'éditeur de texte.

### Étape 4 : Lancer votre application

C'est terminé ! Vous n'avez normalement pas besoin de redémarrer.

Cliquez sur "Afficher les applications" (l'icône avec 9 points en bas de votre écran) et cherchez "**Mon Bescherelle**". L'icône de votre application devrait apparaître. Vous pouvez la lancer depuis ce menu et même faire un clic droit pour l'ajouter à vos favoris dans la barre latérale.
