# -*- coding: utf-8 -*-
"""
Created on Mon Mar 13 21:11:47 2023

@author: boyem
"""

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

# Charger l'ensemble de données iris
iris = load_iris()

# Diviser l'ensemble de données en ensembles d'entraînement et de test
X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target, random_state=0)

# Créer un modèle SVM avec noyau linéaire
model = SVC(kernel='linear', C=1.0)

# Entraîner le modèle sur l'ensemble d'entraînement
model.fit(X_train, y_train)

# Utiliser le modèle pour prédire les classes sur l'ensemble de test
y_pred = model.predict(X_test)

# Calculer la précision du modèle
accuracy = model.score(X_test, y_test)

# Imprimer la précision du modèle
print("Accuracy: {:.2f}%".format(accuracy * 100))
