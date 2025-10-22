import pandas as pd

def excel_kullanicilari_oku(Kullanici,konum):
    df = pd.read_excel(konum)
    return df[Kullanici]


def _yaz(liste,konum):
    pd.DataFrame(liste).to_excel(konum, index=False)



