import pandas as pd
from climate_model import *
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("data/historical_data_concentrations_GHG.csv", skiprows=37, encoding="latin-1",
                 skipinitialspace=True, engine="python", on_bad_lines="skip",
                 usecols=["YYYY", "CO2", "CH4", "N2O"])


df = df.apply(pd.to_numeric, errors="coerce").dropna()
df = df.drop(0)


year = np.array(df["YYYY"].tolist())
co2 = np.array(df["CO2"].tolist())
n2o = np.array(df["N2O"].tolist())
ch4 = np.array(df["CH4"].tolist())


S = Surface()

temp_list = []
for i in range(len(co2)):
    atmosphere_insert = Atmosphere(co2[i], n2o[i], ch4[i])
    E = Earth(S, atmosphere_insert)
    temp_list.append(E.mean_temp())



plt.plot(year, temp_list, '+', color = 'red', scalex= True, scaley= True)
plt.grid()
plt.show()

print()