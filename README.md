# Cryptanalyse des mots de passe

Sujet 5 du module Protocoles de sécurité et cryptanalyse. La question du projet est de mesurer la résistance de différents mécanismes de stockage des mots de passe face aux tentatives hors ligne.

## Exigences de la fiche

- Créer une base fictive de mots de passe et d’empreintes, avec plusieurs longueurs et niveaux de complexité.
- Développer en Python une approche par dictionnaire et une recherche exhaustive sur un espace de test limité. Comparer leurs temps et leurs taux de récupération.
- Étudier l’effet du sel sur le précalcul. Comparer SHA‑256, bcrypt et Argon2 selon l’environnement disponible.
- Mesurer les essais par seconde, présenter les résultats dans des tableaux et graphiques, puis en tirer des recommandations.
- Analyser le jeu inédit fourni par l’enseignant lors du challenge final.

| Livrable demandé | Contenu |
| --- | --- |
| Rapport | Rédaction en LaTeX, remise en PDF |
| Documentation technique | Modèle mathématique, architecture, captures d’écran, résultats, tableaux et graphiques |
| Éléments de reproduction | Code source, scripts, notebooks, jeux de tests et README |
| Présentation | PowerPoint ou équivalent |
| Vidéo | Démonstration de deux minutes |
| Challenge final | Résultats sur le jeu inédit fourni par l’enseignant |

## Déroulement proposé pour le trinôme

| Étape | Travail | Critère de validation |
| --- | --- | --- |
| 1. Effet du sel | Observer les empreintes de trois comptes fictifs. | Expliquer pourquoi les comptes A et B ont la même empreinte dans une condition et des empreintes différentes dans l’autre. |
| 2. Corpus et stratégies | Définir des profils fictifs et simuler le dictionnaire et la recherche exhaustive dans un espace jouet. | Expliquer l’influence de l’ordre des candidats, de la couverture du dictionnaire et de la taille de l’espace de recherche. |
| 3. Mesures de coût | Chronométrer SHA‑256, bcrypt et Argon2id sur des entrées connues, avec plusieurs répétitions. | Documenter la machine, les versions, les paramètres et le débit médian de chaque variante. |
| 4. Analyse | Produire les tableaux et graphiques, expliquer les limites et rédiger les recommandations. | Distinguer les coûts mesurés des taux obtenus par simulation. |
| 5. Restitution | Préparer le rapport, la documentation, le diaporama et la vidéo. Examiner le jeu inédit quand il sera fourni. | Retrouver la méthode et la provenance de chaque résultat présenté. |

Répartition proposée pour la première phase du projet. Une personne tient le corpus et la documentation, une autre prépare les expériences Python et la troisième prépare les mesures et les graphiques. Chacun explique sa contribution aux deux autres avant d’intégrer les résultats au rapport.

## Étape 1 · Première expérience

Depuis le dossier du projet, avec Python 3 :

```powershell
python .\experience_sel.py
```

Le script utilise `hashlib` et `secrets` de la bibliothèque standard. A et B partagent le même mot de passe fictif, tandis que C utilise une valeur différente de même longueur. Le script calcule d’abord `SHA256(mot_de_passe)`, puis `SHA256(sel + mot_de_passe)` avec un sel aléatoire de 16 octets par compte. Il affiche des préfixes pour la lisibilité et compare les 32 octets de chaque empreinte.

| Condition | A et B ont la même empreinte | Empreintes distinctes |
| --- | --- | --- |
| SHA‑256 sans sel | Oui | 2 sur 3 |
| SHA‑256 avec un sel par compte | Non | 3 sur 3 |

Les préfixes salés changent à chaque exécution. Sans sel, une empreinte calculée pour un candidat peut servir à la comparaison avec tous les comptes. Avec des sels distincts, le calcul dépend à la fois du candidat et du sel du compte. Cela limite la réutilisation des tables précalculées. Le sel se conserve avec l’empreinte. SHA‑256 sert ici de témoin expérimental. Pour le stockage de mots de passe, OWASP recommande une fonction dédiée comme Argon2id. [OWASP, Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)

## Mesures à préparer

- **Débit** = nombre d’opérations chronométrées ÷ durée en secondes. Relever la médiane de plusieurs répétitions sur la même machine et préciser le coût configuré de bcrypt ainsi que la mémoire, le nombre de passes et le parallélisme d’Argon2id. [RFC 9106, paramètres d’Argon2](https://www.rfc-editor.org/rfc/rfc9106.html#section-3.1)
- **Taux de récupération simulé** = nombre de comptes dont le mot de passe fictif figure parmi les candidats visités dans le budget fixé ÷ nombre total de comptes de la simulation. Comparer les stratégies sur les mêmes comptes, avec le même budget, et donner les résultats par profil.
