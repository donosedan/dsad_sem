import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# 1. Load dataset
iris=load_iris()
X=iris.data
y=iris.target

# 2. Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)


#3. Train LDA model
lda = LinearDiscriminantAnalysis(n_components=2)
lda.fit(X_train, y_train)

#4. Clasification
prediction=lda.predict(X_test)
print("Accuracy:", accuracy_score(y_test, prediction))

#5. Dimensionality reduction for visualization
X_lda = lda.transform(X)

plt.figure(figsize=(8, 6))

for i, name in enumerate(iris.target_names):
    plt.scatter(X_lda[y == i, 0], X_lda[y == i, 1], label=name)

plt.xlabel('Linear Discriminant 1')
plt.ylabel('Linear Discriminant 2')
plt.title('LDA - IRIS dataset')
plt.legend()
plt.show()






