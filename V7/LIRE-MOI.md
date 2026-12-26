# OMEGA Nexus V7 • Édition locale Windows

## Démarrer

1. Extrais le dossier V7 dans un emplacement personnel accessible en écriture, distinct de V6, par exemple F:\ia\V7.
2. Double-clique sur Ouvrir-OMEGA.cmd. Python 3.10 ou plus récent suffit. Aucun paquet Python à installer. En cas de problème, ouvre un terminal dans ce dossier et lance python nexus.py.
3. Le tableau de bord s’ouvre sur http://127.0.0.1:8997/ et reste en attente. Laisse la console ouverte. Si le port est occupé, vérifie que V7 ne tourne pas déjà.
4. Pour un essai, clique sur Exemple fictif. Vérifie avec ollama list quel modèle local est installé. Ollama doit être disponible sur le port 11434. Sélectionne le nom exact, puis Préparer l’analyse. Tape LANCER et confirme pour une seule mission de dix étapes.

Le profil initial qwen3.5:4b privilégie un modèle compact pour une carte de 8 Go. Un seul calcul à la fois, contexte de 4096 jetons et 360 jetons générés au maximum par rôle. Les textes longs peuvent être tronqués. Décharge du modèle demandée après deux minutes d’inactivité. Les performances réelles dépendent du modèle et de la mémoire disponible. Aucun paramètre système ou pilote modifié.

## Rechercher et vérifier

Recherche fonctionne indépendamment des agents. Utilise Rechercher maintenant pour envoyer une requête à ton instance SearXNG sur le port 8080 avec le format JSON activé. Si le service est arrêté, colle simplement des notes dans Mission. Aucun démarrage automatique de Docker ou WSL. Les moteurs externes peuvent recevoir les termes de la recherche. Ne saisis aucune donnée privée dans la requête.

Contrôler le lien effectue sur demande une requête HTTPS HEAD directe vers le domaine de la source, sans suivre les redirections. Le site voit ton adresse IP. Certains serveurs refusent cette méthode. Une page accessible ne prouve ni la véracité ni la disponibilité d’une offre. Ouvre la source et vérifie date, employeur, rémunération et conditions. Ajoute les pistes utiles aux notes, puis reviens à Mission. Le modèle reçoit les extraits retenus, pas le contenu complet des pages.

## Garder la main

Chaque rôle reçoit les notes et les 300 premiers caractères des réponses précédentes. Le rapport affiche la synthèse en premier. Vérifie les informations et les calculs. Relis et corrige le brouillon de NEXUS avant de valider sa copie. Les modifications du brouillon restent dans le formulaire, seule la réponse initiale est archivée. L’envoi se fait entièrement hors de V7. Aucun accès à Gmail ni aux CV.

Pour arrêter une mission, clique sur Arrêter après cet agent dans Mission. Le calcul actuel peut encore finir. Fermer l’onglet ne stoppe pas le serveur. Ferme-le par Ctrl+C dans sa console. Aucune reprise automatique au démarrage.

Historique permet de reprendre les notes d'une mission dans le formulaire, sans relancer les agents. Les données restent en clair dans memoire.sqlite3. Ne partage pas ce fichier, ses journaux éventuels ni ton dossier de travail. Cette édition locale est destinée à un ordinateur personnel de confiance. Ne l’expose pas à Internet.

## Tests

Dans le dossier V7, lance python -m unittest -v. Ces tests emploient une base temporaire et des réponses simulées. La version distribuée a été testée dans un environnement Linux avec Chromium, sans le PC Windows cible, ses modèles ni les moteurs de recherche réels.
