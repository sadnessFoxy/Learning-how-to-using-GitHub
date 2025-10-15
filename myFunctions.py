def cong_hai_so(x,y):
    return x + y

def tru_hai_so(x,y):
    return x - y

import pyreadstat
df,meta = pyreadstat.read_sav("C:/Users/turhy/Downloads/DATA_215.sav")
print(df)
df.to_excel("C:/Users/turhy/Downloads/Data_215_output.xlsx", index=False)