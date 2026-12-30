# Explications Projet : pourquoi le projet final est dans un autre dépôt

## Le lien

Projet final : https://github.com/HENRIDVX/esilv-marketpulse-g01-tHANE

## Ce que dit le sujet

Le cadrage commun du projet final (version 2.0 du 06/12/2026) impose deux règles sur le dépôt :

- dans la partie 1 (la mission), le projet final doit repartir d'un nouveau dépôt GitHub vierge, distinct des forks et des dépôts de travaux pratiques. On peut consulter les supports du cours et réutiliser les principes et le squelette vus en TD, mais il faut reconstruire, comprendre, documenter et intégrer notre propre application, sans recopier le dépôt starter comme livrable final
- dans la partie 3 (équipes et dépôt GitHub), il faut créer un dépôt réellement neuf par équipe, sans fork du starter

Or ce dépôt-ci est un fork du starter du professeur et contient tout l'historique des TD. Il ne pouvait donc pas servir pour le projet final.

## Ce qu'on a fait

- on a gardé ce dépôt tel quel, comme trace des TD01 à TD12 et de la v1.0.0
- on a créé un nouveau dépôt vide sur GitHub (avec New repository, sans fork, sans template et sans import), avec un nouvel historique qui part de zéro
- on a reconstruit l'application étape par étape dans ce nouveau dépôt, sans copier les fichiers des TD

## Ce qui a été réutilisé des TD (les principes seulement)

- le format commun des lignes de données (date, ticker, open, high, low, close, volume)
- l'alignement des séries sur leurs dates communes
- les calculs de base : rendement sur la période, base 100, écart de performance face à l'indice
- la séparation en couches : récupération des données, calculs, affichage

## Ce qui change par rapport aux TD

| | Dépôt des TD (v1.0.0) | Projet final |
|---|---|---|
| Dépôt | fork du starter | nouveau dépôt vierge |
| Actifs | AAPL contre le S&P 500 | LVMH et TotalEnergies contre le CAC 40 |
| Période | 1 mois | 1 an, avec un sélecteur 1M / 3M / 6M / 1A |
| Dashboard | statique | interactif (callback sur la période) |
| Tests | aucun | tests pytest sur des données locales |
| CI | aucune | GitHub Actions avec ruff et pytest |
| Documentation | README des TD | cahier des charges docs/PROJECT_SCOPE.md |

AAPL n'est pas reprise dans le projet final, car le sujet l'exclut : elle a déjà été utilisée en TD.