import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.decomposition import FactorAnalysis

date=pd.read_csv("Wholesale customers data.csv")

variabile=["Fresh", "Milk", "Grocery", "Frozen", "Detergents_Paper", "Delicassen"]
x=date[variabile]

scaler=StandardScaler()
x_std=scaler.fit_transform(x)

r=x.corr()

plt.figure(figsize=(10,7))
sns.heatmap(r, annot=True, cmap="RdYlBu", vmin=-1, vmax=1)
plt.title("Matrice corelatie")
plt.show()

fa=FactorAnalysis(n_components=2)
fa.fit(x_std)

loadings=fa.components_.T

t_loadings=pd.DataFrame(loadings, index=variabile, columns=["F1", "F2"])

print(t_loadings)

plt.figure(figsize=(7,6))
sns.heatmap(t_loadings, annot=True, cmap="RdYlBu", vmin=-1, vmax=1)
plt.title("Incarcaturi factoriale")
plt.show()


comunalitati=np.sum(loadings**2, axis=1)
unicitati=fa.noise_variance_

t=pd.DataFrame({"Comunalitate": comunalitati, "Unicitate": unicitati}, index=variabile)

print(t.round(3))


scoruri=fa.transform(x_std)

plt.figure(figsize=(9,6))
plt.scatter(scoruri[:,0], scoruri[:,1])
plt.xlabel("Fct 1")
plt.ylabel("Fct 2")
plt.title("Reprezentare clienti in spatiul fact")
plt.show()















