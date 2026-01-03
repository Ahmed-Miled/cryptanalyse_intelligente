
## 🏆 Participant gagnant en Nuit de l'Info
Membre de l'équipe C++ / zgougou 
---
---
# 🔐 Cryptanalyse Intelligente Automatique (P1-C1) 
## 📚 Contexte académique
Ce projet s’inscrit dans le cadre du **Mini-Projet 1 : Breaking the Code**  
Option **P1-C1 : Cryptanalyse intelligente automatique**.

L’objectif est de concevoir un outil capable d’analyser automatiquement un
message chiffré **sans connaissance préalable de la clé**, en imitant le
raisonnement d’un analyste en cybersécurité.

---

## 🎯 Objectifs du projet

- Analyser un message chiffré inconnu
- Tester automatiquement plusieurs hypothèses de déchiffrement
- Évaluer la qualité linguistique des résultats
- Sélectionner la solution la plus crédible
- Fournir un résultat lisible pour un humain

---

## 🧠 Principe de fonctionnement

Le programme attaque un **chiffrement de César** en :

1. Testant toutes les clés possibles (0 à 25)
2. Déchiffrant le message pour chaque clé
3. Calculant un score linguistique basé sur les fréquences
   des lettres en français
4. Classant automatiquement les résultats
5. Sélectionnant le texte clair le plus probable

