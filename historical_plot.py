import pandas as pd
from climate_model import *
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("data/historical_data_concentrations_GHG.csv", skiprows=37, encoding="latin-1",
                 skipinitialspace=True, engine="python", on_bad_lines="skip",
                 usecols=["YYYY", "CO2", "CH4", "N2O"])


df = df.apply(pd.to_numeric, errors="coerce").dropna()
df = df.drop(0)



df_temp = pd.read_csv("data/gistemp_global.csv", on_bad_lines="skip", usecols = ["Year", "J-D"])

real_temp_list = df_temp["J-D"].to_list()
real_temp_array =  np.array(real_temp_list)
real_temp_array = pd.to_numeric(real_temp_array, errors= "coerce")

real_temp_array = real_temp_array + 287.15
real_year_list = df_temp["Year"].to_list()


year = np.array(df["YYYY"].tolist())
co2 = np.array(df["CO2"].tolist())
n2o = np.array(df["N2O"].tolist())
ch4 = np.array(df["CH4"].tolist())


def temp_list_albedo(albedo):
    temp_list = []
    for i in range(len(co2)):
        atmosphere_insert = atmosphere_insert = Atmosphere(co2[i], n2o[i], ch4[i], albedo)
        E = Earth(atmosphere_insert, albedo)
        temp_list.append(E.mean_temp())
    return temp_list

temp_list_0_3 = temp_list_albedo(0.3)


plt.plot(year, temp_list_0_3, '+', color = 'red', scalex= True, scaley= True, label = "Modell, albedo = 0.3")
plt.plot(real_year_list, real_temp_array, 'x', color = 'green', label = "Riktig data")
plt.legend()
plt.xlabel("År")
plt.ylabel("Temperatur (Kelvin)")
plt.title("Modellerad respektive observerad global medeltemperatur")
plt.grid()
plt.show()
