import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from climate_model import *

# --- Modellerad temperatur från historiska växthusgaskoncentrationer ---
df = pd.read_csv("data/historical_data_concentrations_GHG.csv", skiprows=37, encoding="latin-1",
                 skipinitialspace=True, engine="python", on_bad_lines="skip",
                 usecols=["YYYY", "CO2", "CH4", "N2O"])
df = df.apply(pd.to_numeric, errors="coerce").dropna()
df = df.drop(0)

model_temp = []
for co2, ch4, n2o in zip(df["CO2"], df["CH4"], df["N2O"]):
    E = Earth(Atmosphere(co2, n2o, ch4, 0.3), 0.3)
    model_temp.append(E.mean_temp())

df_model = pd.DataFrame({"Year": df["YYYY"].astype(int).to_numpy(), "model": model_temp})

# --- Observerad temperatur (GISTEMP, anomali + 287.15 K som i historical_plot.py) ---
df_real = pd.read_csv("data/gistemp_global.csv", on_bad_lines="skip", usecols=["Year", "J-D"])
df_real["Year"] = pd.to_numeric(df_real["Year"], errors="coerce")
df_real["real"] = pd.to_numeric(df_real["J-D"], errors="coerce") + 287.15
df_real = df_real.dropna(subset=["Year", "real"])
df_real["Year"] = df_real["Year"].astype(int)

# --- Matcha på år och beräkna fel (modell - verklig) ---
merged = pd.merge(df_model, df_real[["Year", "real"]], on="Year")
merged["error"] = (merged["model"] - merged["real"])


average_error_1880_1980 = merged.loc[merged["Year"].between(1880, 1980), "error"]

average_error_1980_2019 = merged.loc[merged["Year"].between(1980, 2019), "error"]

print(f'Medelfel mellan 1980 och 2019 var {average_error_1980_2019.mean()}')

print(f'Medelfel mellan 1880 och 1980 var {average_error_1880_1980.mean()}')


plt.plot(merged["Year"], merged["error"], '+', color="blue", label="Absolutfel |modell − observerad|")
plt.axhline(0, color="black", linewidth=1)
plt.legend()
plt.xlabel("År")
plt.ylabel("Absolutfel i temperatur (Kelvin)")
plt.title("Modellens absoluta temperaturfel jämfört med observerad global medeltemperatur")
plt.grid()
plt.show()
