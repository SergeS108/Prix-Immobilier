# Prix-Immobilier
# 🏠 Prédiction des Prix Immobiliers avec Machine Learning

## 📌 Description

Ce projet consiste à analyser et prédire les prix de biens immobiliers à partir d’un dataset contenant différentes caractéristiques (surface, nombre de pièces, date, etc.).

Il met en œuvre un pipeline complet de **data science** :

* Prétraitement des données
* Analyse exploratoire (EDA)
* Visualisation
* Modélisation avec Machine Learning
* Évaluation des performances

---

## 🎯 Objectifs

* Comprendre les facteurs influençant les prix immobiliers
* Visualiser les relations entre variables
* Construire des modèles prédictifs performants
* Comparer différents algorithmes

---

## 🚀 Fonctionnalités

### 📊 Analyse des données

* Conversion de la variable `date`
* Extraction de nouvelles variables : `year`, `month`, `day`
* Vérification des valeurs manquantes

### 📈 Visualisation

* Scatter plot : relation entre surface habitable et prix
* Heatmap des corrélations entre variables numériques

### 🤖 Modélisation

Deux modèles sont implémentés :

* **Régression Linéaire**
* **Random Forest Regressor**

### 📉 Évaluation

* R² Score (coefficient de détermination)
* RMSE (Root Mean Squared Error)

---

## 🛠️ Technologies utilisées

* Python 🐍
* Pandas & NumPy
* Matplotlib & Seaborn
* Scikit-learn

---

## 📂 Structure du projet

```bash
📁 real-estate-ml
 ├── data/
 │    └── house_prices.csv
 ├── src/
 │    └── main.py
 ├── README.md
 └── requirements.txt
```

---

## ▶️ Utilisation

### 1. Cloner le projet

```bash
git clone https://github.com/ton-username/real-estate-ml.git
```

### 2. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 3. Lancer le script

```bash
python main.py
```

---

## 📊 Dataset

Le dataset contient des informations sur des biens immobiliers, notamment :

* Prix (`price`)
* Surface habitable (`sqft_living`)
* Nombre de chambres et salles de bain
* Année de construction
* Date de vente

---

## 📌 Résultats attendus

Le script affiche les performances des modèles :

```bash
R2 LR : ...
RMSE LR : ...

R2 RF : ...
RMSE RF : ...
```

👉 Ces métriques permettent de comparer la précision des modèles.

---

## ⚠️ Remarques importantes

* Le chemin du dataset est actuellement local :

```python
"C:\\Users\\...\\house_prices.csv"
```

 À adapter selon votre environnement.

* Certaines variables sont supprimées (`date`, `waterfront`, `condition`) pour simplifier le modèle.



## Améliorations possibles

* Optimisation des hyperparamètres (GridSearchCV)
* Ajout d’autres modèles (XGBoost, Gradient Boosting)
* Feature engineering avancé
* Déploiement en API ou application web
* Ajout d’une interface utilisateur

🧑‍💻 Auteur

Projet réalisé dans le cadre d’un apprentissage en Data Science et Machine Learning.

📜 Licence

Projet open-source à but éducatif.

