import pandas as pd

firme=pd.read_csv("I2014.csv")
populatie=pd.read_csv("PopulatieLocalitati.csv")

#1
c1=firme[firme["NrSal"]>0]
c1["Raport CA/NrSal"]=c1["TotalCifraAfaceri"]/c1["NrSal"]

c1=c1[["Siruta", "DenLocalitate", "Raport CA/NrSal"]]
c1=c1.sort_values("Raport CA/NrSal", ascending=False)

c1.to_csv("Output1.csv", index=False)


#2
tabel=firme.merge(populatie, on="Siruta")
c2=tabel.groupby("Judet")[["NrSal", "Populatie"]].sum()

c2["Rata ocuparii"]=c2["NrSal"]/c2["Populatie"]*1000

c2=c2[["Rata ocuparii"]]
c2=c2.sort_values("Rata ocuparii", ascending=False)

c2.to_csv("Output2.csv")


#3
c3=tabel
c3["ProfitPerLocuitor"]=c3["TotalProfit"]/c3["Populatie"]

indici=c3.groupby("Judet")["ProfitPerLocuitor"].idxmax()
c3=c3.loc[indici, ["Judet", "DenLocalitate"]]

c3.to_csv("Output3.csv", index=False)


#4
indicatori=["NrFirme", "NrSal", "TotalCifraAfaceri", "TotalProfit", "TotalPierdere"]

def mediePonderata(grup):
    return grup[indicatori].apply(lambda x: (x*grup["Populatie"]).sum()/grup["Populatie"].sum())

c4=tabel.groupby("Judet").apply(mediePonderata, include_groups=False)
c4=c4.round(3)

c4.to_csv("Output4.csv")


















