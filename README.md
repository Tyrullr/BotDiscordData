# Projet Data : Bot Discord & Tableau de Bord Web

Bienvenue sur mon projet d'analyse de donnees ! Ce projet combine la collecte de donnees en temps reel via l'API Discord et leur visualisation sur une application web interactive.

## A propos du projet
L'objectif de ce projet est d'analyser l'activite d'un serveur Discord pour en degager des tendances, le tout sans compromettre la vie privee des utilisateurs. Aucun contenu de message n'est lu ni stocke ; seules les metadonnees (qui, quand, ou) sont conservees.

Le projet est divise en deux parties :
* Un Bot Discord (developpe en Python) qui ecoute le serveur en continu et stocke les evenements dans une base de donnees SQLite locale.
* Un Dashboard Web (cree avec Streamlit et Plotly) qui lit cette base de donnees pour generer des graphiques et des statistiques claires.

## Fonctionnalites principales
* Suivi de l'activite textuelle : Analyse du volume de messages par jour et reperage des heures de pointe.
* Suivi de l'activite vocale : Calcul precis du temps passe en salon vocal pour chaque membre.
* Classements : Generation de "Leaderboards" pour mettre en avant les membres les plus actifs (texte et voix).
* Suivi de la communaute : Historique des arrivees et evolution globale du nombre de membres.

## Prerequis
Pour faire tourner ce projet sur votre machine, vous aurez besoin de :
* Python 3.9 ou une version superieure.
* Un compte developpeur Discord avec un Bot cree, invite sur votre serveur, et dont les "Privileged Intents" (Presence, Server Members, Message Content) sont actives.

## Installation
1. Clonez ou telechargez ce repertoire sur votre machine locale.
2. Installez les bibliotheques requises en ouvrant votre terminal a la racine du projet :
   ```bash
   pip install discord.py streamlit pandas plotly python-dotenv
    ```

## Comment lancer le projet ?

Le projet est compose de deux scripts

**1. Lancer le Bot Discord (La collecte de donnees)**
Dans votre premier terminal, assurez-vous d'etre a la racine du projet et executez la commande suivante :
projet :
    ```bash
    python bot/bot.py
    ```


**2. Lancer le Dashboard Web (La visualisation)**
Laissez le premier terminal tourner. Ouvrez un second terminal, placez-vous egalement a la racine du projet, et executez :

projet :
    ```bash
    streamlit run dashboard/app.py
    ```