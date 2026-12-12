import numpy as np
import pandas as pd

industria_alim=pd.read_csv("data_in/IndustriaAlimentara.csv",index_col=0)

#1
industrii=list(industria_alim)[1:]

# angajati=industria_alim[industrii].apply(func=lambda x: x.sum(), axis=1)

# cerinta1=industria_alim[angajati>0]

# cerinta1.to_csv("data_out/cerinta1.csv")

# print(cerinta1.shape)


#2
# cerinta2=industria_alim[industrii].apply(func=lambda x: (x*100) / (x.sum()), axis=1)

# cerinta2=cerinta2.fillna(0)

# assert isinstance(cerinta2, pd.DataFrame)

# cerinta2.insert(0, "Localitate", industria_alim["Localitate"])

# cerinta2.to_csv("data_out/cerinta2.csv")

# print(cerinta2.shape)


#3
populatie=pd.read_csv("data_in/PopulatieLocalitati.csv",index_col=0)

industria_alim_loc=industria_alim.merge(populatie, left_index=True, right_index=True)

industria_alim_judet=industria_alim_loc[industrii+["Populatie", "Judet"]].groupby("Judet").sum()

cerinta3=industria_alim_judet.apply(func=lambda x: x[industrii].sum() / x["Populatie"], axis=1)

cerinta3.sort_values(ascending=False)

cerinta3.name="Pondere"

cerinta3.to_csv("data_out/cerinta3.csv")


#4

cerinta4=industria_alim_judet[industrii].apply(func=lambda x: x.idxmax(), axis=1)

cerinta4.name="Activitate"

cerinta4.to_csv("data_out/cerinta4.csv")


#5
def calcul_medie_ponderata(t: pd.DataFrame):
    x=t.values
    mp=np.average(x[:, :-1], axis=0, weights=x[:,-1])
    return pd.Series(mp, t.columns[:-1])



coduri_judete=pd.read_csv("data_in/Coduri_Judete.csv",index_col=0)

industria_alim_loc_=industria_alim_loc[industrii+["Judet", "Populatie"]].merge(
    coduri_judete["Regiune"], left_on="Judet", right_index=True)

cerinta5=industria_alim_loc_[industrii+["Populatie", "Regiune"]].groupby("Regiune").apply(
    func=calcul_medie_ponderata, include_groups=False)

cerinta5.round(3).to_csv("data_out/cerinta5.csv")

#6
total_national=industria_alim_judet.sum(axis=0)

cerinta6=industria_alim_judet.apply(lambda x: (x[industrii] / total_national[industrii]) / (
    x["Populatie"] / total_national["Populatie"]), axis=1)

cerinta6.round(3).to_csv("data_out/Cerinta6.csv")







