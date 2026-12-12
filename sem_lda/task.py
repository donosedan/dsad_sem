import pandas as pd
import matplotlib.pyplot as plt

from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix


df=pd.read_csv("hernia.csv")

X=df.drop(columns=["No.", "class"])
y=df["class"]

clase_count=y.value_counts()
clase_count.to_csv("clase_count.csv")

medii=df.groupby("class")[X.columns].mean()
print(medii)
medii.to_csv("medii_predictori_pe_clasa.csv")

df.boxplot(column="degree_spondylolisthesis", by="class")
plt.title("Degree spondylolisthesis by class")
plt.suptitle("")
plt.xlabel("Class")
plt.ylabel("Degree spondylolisthesis")
plt.show()

X_train, X_test, y_train, y_test=train_test_split(X, y, test_size=0.3, 
     random_state=42, stratify=y)

lda=LinearDiscriminantAnalysis(n_components=2)
lda.fit(X_train, y_train)
print("Classes:", lda.classes_)
print("Proiors:",lda.priors_)

prediction=lda.predict(X_test)
rezultate=pd.DataFrame({"Actual": y_test, 
                        "Predicted": prediction})
rezultate.to_csv("predictii.csv", index=False)

acuratete=accuracy_score(y_test, prediction)
print("Accuracy:", acuratete)
pd.DataFrame({"Accuracy": [acuratete]}).to_csv("Acuratete_lda.csv", index=False)
cm=confusion_matrix(y_test, prediction, labels=lda.classes_)
#cm_df=pd.DataFrame(cm)
cm_df=pd.DataFrame(cm, index=lda.classes_, columns=lda.classes_)
cm_df.to_csv("CM_lda.csv")

Z=lda.transform(X_train)
Z_df=pd.DataFrame(Z, columns=["Z1", "Z2"])
Z_df.to_csv("z.csv", index=False)

plt.figure(figsize=(8,6))
for name in lda.classes_:
    Z_clasa=Z[y_train==name]
    plt.scatter(Z_clasa[:,0], Z_clasa[:,1], label=name)
    centru=Z_clasa.mean(axis=0)
    plt.scatter(centru[0], centru[1], color="black", marker="X", s=150)
plt.xlabel("Z1")
plt.ylabel("Z2")
plt.title("LDA - Hernia dataset")
plt.legend()
plt.show()

for predictor in X.columns:
    plt.figure(figsize=(8,6))
    for name in lda.classes_:
        valori=df.loc[df["class"]==name, predictor]
        plt.hist(valori, bins=15, alpha=0.5, density=True, label=name)
    plt.xlabel(predictor)
    plt.ylabel("Density")
    plt.title("Distributia pentru "+predictor)
    plt.legend()
    plt.show()

# degree_spondylolisthesis pare sa aiba cea mai buna capacitate de discriminare, deoarece
# separa cel mai clar clasa Spondylolisthesis de celelalte. 








 























