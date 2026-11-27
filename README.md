# FMFF06 – Klimatmodellering

En enkel klimatmodell vi gjort i kursen FMFF06 (Termodynamik). Modellen räknar ut jordens medeltemperatur utifrån växthusgaskoncentrationer i atmosfären och jämför resultatet med uppmätta temperaturer.

## Hur modellen funkar

Jorden ses som en svart kropp med ett atmosfärslager som absorberar en del av strålningen:

```
T = ( S·(1 − α) / (4σ·(1 − f/2)) ) ^ (1/4)
```

- `S` = solkonstanten (1370 W/m²)
- `α` = albedo (0.3)
- `σ` = Stefan–Boltzmanns konstant
- `f` = hur stor andel av strålningen från ytan som atmosfären tar upp

`f` börjar på ett förindustriellt värde (0.754, som ger ca 287 K) och justeras sedan beroende på hur koncentrationerna av **CO₂, CH₄ och N₂O** har ändrats jämfört med år 1750. Strålningsdrivningen för varje gas räknas med formlerna från *Radiative forcing for CO₂, methane and nitrous oxide* (AGU).

## Filer

| Fil | Vad den gör |
|---|---|
| `climate_model.py` | Själva modellen (`Earth`, `Surface`, `Atmosphere`) |
| `historical_plot.py` | Läser in historisk data, kör modellen för varje år och plottar mot verklig temperatur |
| `data/historical_data_concentrations_GHG.csv` | Historiska koncentrationer av CO₂, CH₄ och N₂O |
| `data/gistemp_global.csv` | Uppmätta globala temperaturavvikelser (NASA GISTEMP) |

## Köra det

Du behöver Python med `numpy`, `pandas` och `matplotlib`:

```
pip install numpy pandas matplotlib
python historical_plot.py
```

Plotten visar modellerad temperatur (röda +) och uppmätt temperatur (gröna x) över tid.
