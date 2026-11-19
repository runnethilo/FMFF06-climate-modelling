import pandas as pd

df = pd.read_csv("historical_data_concentrations_GHG.csv", skiprows=37, encoding="latin-1",
                 skipinitialspace=True, engine="python", on_bad_lines="skip")

print(df.head)