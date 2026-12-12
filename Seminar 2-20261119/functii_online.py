import pandas as pd

def nan_replace_df(tabel):
    tabel=tabel.copy()

    for coloana in tabel.select_dtypes(include="number").columns:
        media=tabel[coloana].mean()
        tabel[coloana]=tabel[coloana].fillna(media)    

    return tabel                


 
def salvare_matrice(x, index_linie, index_coloana, fisier):
     tabel=pd.DataFrame(x, index=index_linie, columns=index_coloana)
     
     tabel.to_csv(fisier)
     
     
                     










