# CTF

Ce dépôt rassemble des challenges de type CTF développés en Python et déployés avec Docker.

## Ce que j'ai appris

- Concevoir des applications Web vulnérables avec Flask pour des challenges de cybersécurité.
- Créer des scénarios de sécurité réels : injection SQL, injection de commandes et upload de fichiers mal sécurisés.
- Comprendre les faiblesses d'entrées utilisateur non filtrées et le danger des commandes exécutées avec `shell=True`.
- Manipuler une base de données SQLite et mettre en place des requêtes SQL pour illustrer les risques d'injection.
- Gérer l'upload de fichiers et observer comment des contrôles insuffisants peuvent mener à l'exécution de code ou à la fuite de données.
- Orchestrer plusieurs services avec `docker-compose`, incluant des containers pour les challenges et une instance CTFd.

## Contenu du projet

- `challenges/sqli` : challenge SQL Injection avec formulaire d'authentification vulnérable.
- `challenges/upload` : challenge d'upload de fichier avec vérification d'extension trop permissive.
- `challenges/cmdi` : challenge d'injection de commande par saisie utilisateur.
- `docker-compose.yml` : orchestration de l'application CTF et des services de challenge.
- `main.py` : point d'entrée léger du projet.

## Compétences développées

- Python 3
- Flask
- Sécurité Web / vulnérabilités OWASP
- SQL Injection
- Command Injection
- Contrôle d'upload de fichiers
- Docker / Docker Compose
- Conception de challenges CTF

## Objectif

Ce projet montre ma capacité à créer des challenges sécurisés pour tester les compétences en cybersécurité, tout en maîtrisant le développement Web et l'orchestration de services.

