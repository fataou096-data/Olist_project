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

---

# 📂 Pipeline du Projet

Pour améliorer la lisibilité et la reproductibilité, l’analyse est structurée en plusieurs notebooks :

### 1️⃣ `01_Data_Cleaning_Merging.ipynb`

Nettoyage et fusion des tables principales :

- Customers
- Orders
- Reviews
- Products
- Order Items

---

### 2️⃣ `02_EDA_Visualisation.ipynb`

Analyse exploratoire des données :

- distribution des délais de livraison
- analyse des retards
- disparités régionales
- relations entre variables logistiques

---

### 3️⃣ `03_Inferential_Statistics.ipynb`

Tests statistiques pour valider les hypothèses :

- T-tests  
- ANOVA  
- ANCOVA  
- MANOVA  
- MANCOVA  

---

### 4️⃣ `04_Predictive_Modeling.ipynb`

Modélisation prédictive visant à expliquer ou anticiper la satisfaction client :

- Régression linéaire multiple (score de review)
- Régression logistique (probabilité d’insatisfaction)

---

### 5️⃣ `05_Geographic_Clustering.ipynb`

Segmentation géographique des performances logistiques à l’aide de **K-Means clustering** afin d’identifier :

- des zones logistiques performantes
- des zones présentant des inefficacités structurelles

---

# 🛠️ Technologies & Compétences

### Langages & Librairies

- **Python**
- Pandas
- Scipy
- Statsmodels
- Scikit-learn

### Visualisation

- Matplotlib
- Seaborn
- Tableau

### Méthodes statistiques

- Inférence statistique
- Tests d’hypothèses
- Modélisation multivariée
- Feature engineering géographique

### Machine Learning

- Régression linéaire
- Régression logistique
- Clustering K-Means

---

# 📁 Sources des Données

Le projet utilise le **dataset public Olist** disponible sur Kaggle.

Principales tables utilisées :

### `olist_customers_dataset.csv`

Informations de localisation :

- `customer_state`
- `customer_city`
- `customer_zip_code_prefix`

### `olist_orders_dataset.csv`

Informations temporelles :

- date de commande
- date d'expédition
- date de livraison
- statut de commande

### `olist_order_items_dataset.csv`

Informations commerciales :

- prix des produits
- frais de port
- dimensions et poids

### `olist_products_dataset.csv`

Informations produit :

- catégories
- poids
- volume

---

# ▶️ Comment utiliser ce dépôt

1. Clonez le dépôt

```bash
git clone <repo_url>





Pour faire bonne figure face à un recruteur, surtout avec un projet aussi complet que « Analyse de la Performance Logistique et Impact sur l'Expérience Client », l'approche de plusieurs notebooks séparés par étape est de loin la plus professionnelle et la plus efficace.
Voici pourquoi cette approche est préférable pour votre projet basé sur le dataset Olist :
1. Clarté et modularité (La vision "Data Pipeline")
Un recruteur ne dispose souvent que de quelques minutes pour évaluer votre travail. S'il doit scroller dans un notebook de 3 000 lignes, il risque de passer à côté de vos compétences clés. En séparant le projet, vous montrez que vous savez structurer un workflow analytique complexe :
Notebook 01 : Data Cleaning & Merging. Vous montrez comment vous joignez les fichiers (ex: olist_customers_dataset.csv avec orders et reviews) en gérant les colonnes comme customer_id, customer_unique_id et les préfixes de codes postaux
.
Notebook 02 : EDA & Visualisation. Focus sur les disparités géographiques entre les États (SP, RJ, MG, etc.) et la distribution des délais
.
Notebook 03 : Statistiques Inférentielles. C'est ici que vous isolez vos tests T, ANOVA et MANOVA pour prouver scientifiquement vos hypothèses logistiques.
Notebook 04 : Machine Learning. Partie dédiée à la régression et à la classification pour prédire le review_score.
Notebook 05 : Clustering. Segmentation des zones géographiques via K-Means.
2. Éviter la surcharge cognitive
Votre projet mobilise des compétences très variées (EDA, MANCOVA, Clustering, etc.). Mélanger des analyses de covariance complexes avec du nettoyage de données brut dans un seul fichier rend la lecture pénible. Séparer les notebooks permet au recruteur de cliquer directement sur la partie qui l'intéresse (ex: "Voyons comment ce candidat traite les tests statistiques avancés").
3. Facilité de débogage et de performance
Le dataset Olist contient près de 100 000 commandes. Un notebook unique contenant toutes les visualisations Seaborn, les calculs de distance et les modèles Scikit-learn peut devenir lent, lourd à charger sur GitHub et difficile à maintenir.
La structure idéale pour votre dépôt GitHub :
Pour que cette approche par notebooks multiples fonctionne, votre README.md doit servir de table des matières interactive.
01_nettoyage_donnees.ipynb : Jointure des tables et gestion des valeurs manquantes.
02_analyse_exploratoire.ipynb : Analyse des flux logistiques par customer_state
.
03_tests_statistiques.ipynb : Validation des hypothèses (ANOVA/MANOVA).
04_modelisation_predictive.ipynb : Régression et classification de la satisfaction.
05_segmentation_geographique.ipynb : Clustering des zones de performance.
Le petit plus qui impressionne : Si vous choisissez plusieurs notebooks, assurez-vous de sauvegarder vos données nettoyées dans un fichier intermédiaire (ex: olist_processed.csv) à la fin du premier notebook, afin que les suivants puissent être exécutés indépendamment. Cela prouve que vous comprenez les enjeux de production et d'architecture de données.
