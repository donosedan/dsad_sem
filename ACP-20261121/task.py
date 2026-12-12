import pandas as pd
from sklearn.preprocessing import StandardScaler
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
import numpy as np

date=pd.read_csv("Wholesale customers data.csv")

variabile=["Fresh","Milk","Grocery","Frozen","Detergents_Paper","Delicassen"]

x=date[variabile]

#print(x.head())
#print(x.shape)


scaler=StandardScaler()
x_std=scaler.fit_transform(x)


r=x.corr()

plt.figure(figsize=(10,7))
sns.heatmap(r,annot=True,cmap="RdYlBu",vmin=-1,vmax=1)
plt.title("Corelation Matrix")
plt.show()


pca=PCA()
pca.fit(x_std)

procente=pca.explained_variance_ratio_*100
print(procente)


procente_cumulate=np.cumsum(procente)

nr_comp=np.where(procente_cumulate>=80)[0][0]+1

print("Nr componente necesare:", nr_comp)











