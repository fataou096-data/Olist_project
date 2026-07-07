# 📦 Analyse de la Performance Logistique et de son Impact sur l’Expérience Client (Olist)

> 💡 **Projet en cours** : Ce dépôt contient les travaux actuels d'analyse de données sur le dataset Olist. Les scripts du dossier `src/` sont régulièrement mis à jour.

## 📋 Contexte Business

Le Brésil, par sa dimension continentale, présente des défis logistiques majeurs pour le e-commerce. Pour une marketplace comme **Olist**, la performance logistique ne constitue pas uniquement une métrique opérationnelle : elle représente un levier déterminant de **satisfaction client, de fidélisation et de réputation de la plateforme**.

Dans un environnement où la concurrence entre plateformes est forte, les retards de livraison peuvent rapidement se traduire par une **dégradation de l’expérience client et une augmentation des avis négatifs**.

**Objectif du projet :**

Analyser les performances logistiques d’Olist afin de comprendre **dans quelle mesure les délais de livraison influencent l’expérience client**, tout en identifiant les facteurs explicatifs tels que la localisation géographique, les caractéristiques des produits et les coûts logistiques.

L’objectif est d’identifier **les sources principales d’inefficacité logistique** et de fournir des insights permettant d’améliorer la satisfaction client.

---

# ❓ Business Questions

L’analyse vise à comprendre comment la performance logistique influence l’expérience client sur la marketplace Olist et à identifier les principaux facteurs expliquant les retards de livraison.

### 1️⃣ Impact des délais sur la satisfaction client

Dans quelle mesure les **délais de livraison** influencent-ils la satisfaction des clients, mesurée par les **scores de review** ?

---

### 2️⃣ Identification des sources de retard dans le cycle de commande

Les retards observés dans la livraison proviennent-ils principalement :

- du temps de **validation de la commande et du paiement** (statut *pending*)  
- du **temps de préparation des vendeurs** avant expédition  
- ou du **temps de transport logistique** jusqu’au client ?

Cette analyse vise à identifier les **étapes du processus de traitement des commandes les plus critiques**.

---

### 3️⃣ Seuil de tolérance des clients face aux retards

À partir de combien de jours de retard observe-t-on une **dégradation significative de la satisfaction client** et une augmentation des avis négatifs ?

Identifier ce seuil permet de définir des **objectifs de performance logistique (SLA)**.



### 4️⃣ Prédiction de la satisfaction client (Classification)

**Objectif**

Construire un modèle permettant de prédire si un client laissera un avis positif ou négatif après réception de sa commande.

**Question métier**

> Quels facteurs influencent le plus la satisfaction client ?



**Applications business**

- Identifier les facteurs ayant le plus d'impact sur la satisfaction.

---

### 5️⃣ Segmentation des vendeurs (Clustering)

**Objectif**

Identifier différents profils de vendeurs selon leurs performances logistiques et commerciales.

**Question métier**

> Existe-t-il plusieurs profils de vendeurs présentant des comportements logistiques similaires ?



**Applications business**

- Identifier les vendeurs les plus performants.
- Accompagner les vendeurs en difficulté.
- Mettre en place des programmes de fidélisation ou de certification.

---
# 📊 Sales & Marketplace Performance Dashboard

## 🎯 Outil

- Power BI et Tableau

---

# 📋 Contexte Business

Pour une marketplace comme **Olist**, suivre la performance commerciale est essentiel afin de piloter la croissance, identifier les catégories les plus rentables et accompagner les vendeurs les plus performants.

Ce tableau de bord offre une vue d'ensemble des ventes, des revenus et de la contribution des différentes catégories, vendeurs et régions.

---

# ❓ Questions Business

### 1. Comment évoluent les ventes et le chiffre d'affaires au fil du temps ?

### 2. Quelles catégories de produits génèrent le plus de chiffre d'affaires ?

### 3.  Quelles régions concentrent le plus de commandes et de revenus ?




---

# 📈 KPI

- Chiffre d'affaires total
- Nombre de commandes
- Nombre de clients
- Nombre de vendeurs actifs
- Panier moyen
- Nombre de catégories vendues

---

# 📊 Visualisations

- KPI Cards
- Courbe d'évolution mensuelle des ventes
- Carte des ventes par État
- Top 10 des catégories par chiffre d'affaires
- Top 10 des vendeurs
- Diagramme de Pareto des ventes
- Treemap des catégories
- Répartition géographique des commandes

---

# 🎯 Valeur métier

- Identifier les principaux moteurs de revenus.
- Repérer les catégories les plus rentables.
- Mesurer la contribution des vendeurs à la croissance.
- Suivre l'évolution de l'activité commerciale.
- Identifier les marchés régionaux les plus performants.

# 📊 Seller Performance Dashboard

## 🎯 Outil

- Power BI et Tableau

---

# 📋 Contexte Business

Les vendeurs constituent un élément clé du succès d'une marketplace. Leur performance influence directement les ventes, la satisfaction des clients et la qualité du service.

Ce tableau de bord permet d'évaluer les performances individuelles des vendeurs selon plusieurs dimensions : activité commerciale, qualité de service, rapidité de livraison et satisfaction client.

---

# ❓ Questions Business

### 1. Quels vendeurs génèrent le plus de chiffre d'affaires et de commandes ?

### 2. Quels vendeurs offrent la meilleure qualité de service (notes clients et délais de livraison) ?

### 3. Existe-t-il une relation entre le volume des ventes et la satisfaction des clients ?

### 4. Quels vendeurs présentent les taux de retard les plus élevés ?

### 5. Quels vendeurs combinent les meilleures performances commerciales et opérationnelles ?

---

# 📈 KPI

- Nombre de vendeurs actifs
- Chiffre d'affaires moyen par vendeur
- Nombre moyen de commandes
- Note moyenne des vendeurs
- Délai moyen de livraison
- Taux de retard des commandes

---

# 📊 Visualisations

- KPI Cards
- Classement des vendeurs par chiffre d'affaires
- Classement des vendeurs par note moyenne
- Scatter Plot : chiffre d'affaires vs note moyenne
- Scatter Plot : délai moyen vs satisfaction client
- Distribution des délais de livraison par vendeur
- Tableau interactif des performances des vendeurs
- Radar Chart des meilleurs vendeurs (optionnel)

---

# 🎯 Valeur métier

- Identifier les vendeurs les plus performants.
- Détecter les vendeurs nécessitant un accompagnement.
- Évaluer l'impact de la qualité de service sur les performances commerciales.
- Aider à la mise en place d'actions de fidélisation ou d'amélioration auprès des vendeurs.
- Faciliter les décisions stratégiques concernant les partenaires de la marketplace.