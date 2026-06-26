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

---

### 4️⃣ Relation entre le prix des produits et les délais de livraison

Existe-t-il une relation entre le **prix des produits** et leur **délai de livraison** ?

Les produits plus chers bénéficient-ils d’un **traitement logistique plus rapide** ?

---

### 5️⃣ Relation entre frais de livraison, délais de livraison et satisfaction client

Existe-t-il une relation entre les **frais de livraison** et les **délais de livraison** ?

Les clients qui paient des frais de port plus élevés bénéficient-ils :

- de **délais de livraison plus courts** ?
- d’une **meilleure satisfaction client** ?

Autrement dit, payer plus cher garantit-il réellement une **livraison plus rapide et une meilleure expérience client** ?

---

### 6️⃣ Impact de la catégorie de produit

Certaines **catégories de produits** sont-elles associées à :

- des **délais de livraison plus longs**
- une **satisfaction client plus faible** ?

Certaines catégories peuvent nécessiter des **processus logistiques plus complexes**.

---

### 7️⃣ Disparités logistiques régionales

Existe-t-il des **différences significatives de performance logistique entre les régions du Brésil**, notamment en termes :

- de **délais de livraison**
- de **frais de port** ?

Si ces disparités existent, dans quelle mesure peuvent-elles être expliquées par la **distance géographique entre les vendeurs et les clients** ?

---

### 8️⃣ Inefficacités logistiques structurelles

Les disparités logistiques observées entre les régions s'expliquent-elles uniquement par :

- la **distance entre le vendeur et le client**
- le **poids ou le volume des produits**

ou existe-t-il des **inefficacités logistiques propres à certaines régions** ?
---

### 📊 Logique de Modélisation Statistique

Afin de répondre aux différentes questions business, plusieurs méthodes statistiques sont utilisées pour analyser les relations entre les variables logistiques, économiques et géographiques.

| Méthode Statistique | Variable Indépendante (IV) | Variables Dépendantes (DV) | Covariables (CV) | Objectif |
| :--- | :--- | :--- | :--- | :--- |
| **Régression Linéaire** | Délai de livraison | Review Score | - | Mesurer l'impact des délais de livraison sur la satisfaction client |
| **Régression Multiple** | Pending Time, Seller Preparation Time, Shipping Time | Review Score | - | Identifier les étapes du cycle de commande qui influencent le plus la satisfaction client |
| **ANOVA** | Groupe de retard | Review Score | - | Identifier le seuil de retard à partir duquel la satisfaction client diminue significativement |
| **Régression Linéaire** | Prix du produit | Délai de livraison | - | Analyser si les produits plus chers bénéficient de délais de livraison différents |
| **Régression Multiple** | Frais de livraison (`freight_value`), Délai de livraison | Review Score | - | Étudier si payer plus cher garantit une livraison plus rapide et une meilleure satisfaction |
| **MANOVA** | Catégorie de produit | Délai de livraison, Review Score | - | Analyser l'impact de la catégorie de produit sur la performance logistique et la satisfaction client |
| **MANOVA** | Région du client | Délai de livraison, Frais de port | - | Identifier les disparités logistiques régionales |
| **MANCOVA** | Région du client | Délai de livraison, Review Score | Distance vendeur-client, Poids/Volume du produit | Vérifier si les disparités régionales persistent après contrôle des facteurs géographiques et physiques |
| **Clustering (K-Means)** | Coordonnées géographiques (Zip Codes) | Délai, Retard, Frais de port | - | Identifier des clusters géographiques de performance logistique |

Ces méthodes permettent d'isoler les effets des variables logistiques tout en contrôlant les facteurs pouvant biaiser l'analyse.

---

# 📊 Dashboard Tableau – Outil d’aide à la décision

Un **dashboard interactif Tableau** accompagne cette analyse afin de permettre aux **Operations Managers** d'explorer les performances logistiques et d’identifier rapidement les zones problématiques.

### Visualisations principales

**Heatmap de Satisfaction**

Carte du Brésil par État (`customer_state`) affichant le **score moyen de satisfaction client**.

**Analyse du cycle de livraison**

Graphique à barres empilées montrant le **temps moyen passé dans chaque étape logistique** :

Commande → Expédition → Livraison

**Analyse des coûts logistiques**

Scatter plot montrant la relation entre :

- **poids des produits**
- **frais de port**

avec possibilité de filtrer par **catégorie de produit**.

**Alerting Retard**

Classement des **10 villes avec le plus fort taux de livraisons en retard**.

### Filtres interactifs

- Catégorie de produit  
- Gamme de prix  
- Méthode de paiement  
- Région du client  