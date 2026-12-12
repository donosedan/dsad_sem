import pandas as pd
from functii_online import nan_replace_df
from scipy.spatial.distance import cdist
from functii_online import salvare_matrice

# 1
df = pd.read_csv("winequality-red.csv", sep=";")

# print(df.shape)

# print(df.head())

# print(df.dtypes)


# 2
# print(df.isna())

# print(df["alcohol"].mean())

# print(df["alcohol"].fillna(10))

# df["alcohol"]=df["alcohol"].fillna(df["alcohol"].mean())


# print("Valori NaN inainte:")
# print(df.isna().sum().sum())

# df = nan_replace_df(df)

# print("Valori NaN dupa:")
# print(df.isna().sum().sum())


# df_test = df.copy()

# df_test.loc[0, "alcohol"] = float("nan")

# print("NaN inainte:")
# print(df_test.isna().sum().sum())

# df_test = nan_replace_df(df_test)

# print("NaN dupa:")
# print(df_test.isna().sum().sum())

# print(df_test.loc[0, "alcohol"])


# 3
vinuri_filtrate = df[df["quality"] >= 7]

#print(vinuri_filtrate.shape)

#vinuri_filtrate.to_csv("data_out/vinuri_calitate_min7.csv", index=False)


#4
vinuri_sortate=df.sort_values(by="alcohol", ascending=False)

# top50=vinuri_sortate.head(50)

# print(top50.shape)

# top50.to_csv("data_out/top50_alcohol.csv", index=False)


#5
# medii=df.groupby("quality")[["alcohol", "pH"]].mean().reset_index()

# print(medii)
# print(medii.shape)

# medii.to_csv("data_out/medii_pe_calitate.csv", index=False)

#6

# df["aciditate_totala"]=df["fixed acidity"]+df["volatile acidity"]+df["citric acid"]

# vinuri_aciditate=df[["quality", "alcohol", "aciditate_totala", "pH"]]

# print(vinuri_aciditate.head())
# print(vinuri_aciditate.shape)

# vinuri_aciditate.to_csv("data_out/vinuri_cu_aciditate.csv", index=False)


#7
# medii_alcohol=df.groupby("quality")["alcohol"].mean()

# nota=medii_alcohol.idxmax()

# rezultat=pd.DataFrame({"quality" : [nota]})

# print(rezultat)

# rezultat.to_csv("data_out/calitate_max_alcool.csv", index=False)


#8
# coloane=["fixed acidity", "volatile acidity", "citric acid", "alcohol", "quality"]

# date_selectate=df[coloane]

# R=date_selectate.corr()

# print(type(R))

# R.to_csv("data_out/R.csv")


#9
# media=df["alcohol"].mean()

# deviatie=df["alcohol"].std(ddof=0)

# df["alcohol_std"]=(df["alcohol"]-media)/deviatie

# rezultat=df[["alcohol", "alcohol_std"]]

# print(rezultat.head())
# print(rezultat.shape)

# print(df["alcohol_std"].mean())
# print(df["alcohol_std"].std(ddof=0))

# rezultat.to_csv("data_out/alcohol_standardizat.csv", index=False)

#10

# primele20=df.head(20)

# date=primele20[["fixed acidity", "volatile acidity", "alcohol"]]

# medii=date.mean()

# deviatii=date.std(ddof=0)

# date_std=(date-medii)/deviatii


# D=cdist(date_std, date_std, metric="euclidean")

# print(type(D))
# print(D.shape)
# print(D)


# matrice_distante=pd.DataFrame(D)

# matrice_distante.to_csv("data_out/d_euclid_20.csv", index=False, header=False)


#bonus

primele20=df.head(20)

date=primele20[["fixed acidity", "volatile acidity", "alcohol"]]

medii=date.mean()

deviatii=date.std(ddof=0)

date_std=(date-medii)/deviatii


D=cdist(date_std, date_std, metric="euclidean")

print(type(D))
print(D.shape)

etichete=date_std.index

salvare_matrice(D, etichete, etichete, "data_out/d_euclid_20.csv")



# intrebari orale

# Corelația dintre alcool și calitate arată că există o asociere statistică între cele două 
# variabile, dar nu demonstrează că alcoolul determină calitatea vinului. 
# Relația poate fi influențată de alți factori, precum soiul strugurilor sau 
# procesul de producție.


# Standardizăm variabilele înainte de calcularea distanțelor euclidiene deoarece acestea pot 
# avea unități și scări de măsurare diferite. Fără standardizare, variabilele cu valori 
# numerice mai mari sau cu dispersie mai mare pot domina calculul distanțelor. 
# Prin standardizare, fiecare variabilă ajunge să aibă media 0 și deviația standard 1, 
# ceea ce permite o comparație mai echilibrată.

