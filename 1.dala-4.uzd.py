#Algoritms līdzīgs tādai pašai loģikai, ko izmantotu, lai histogrammu zīmetu ar roku:
    #1. Noteikt min un max
    #2. Aprēķini stabinu platumu (delta)x = (max - min) / stabiņu skaits
    #3. Katrai vērtībai aprēķini, kurā grupā tā iekrīt: i = int((vērtība - min) / (delta)x)
    #4. Saskaitī katru grupu un izveidot to par skaitļu masīvu
    #5. Zīmē kollonas ar plt.bar()

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# 1. Datus nolasa

df_d = pd.read_csv("Daugavpils_T.csv", sep="\t")
t_d  = df_d["temperature"].dropna().to_numpy()  #izfiltrē tikai pilnvērtīgus datus un pārvērš tos par NumPy masīvu

# 2. Histogrammas aprēķins bez np.histogram

n_bins = 50 # cik stabiņu

t_min  = t_d.min()
t_max  = t_d.max()
delta  = (t_max - t_min) /n_bins  #katra stabiņa (bin) platums

bin_skaits = np.zeros(n_bins, dtype=int)  #Izveido tukšu skaitītāju masīvu

# aprēķina kurā stabiņā vērtības iekrīt
for vertiba in t_d:
    i= int((vertiba -t_min) /delta)
    if i== n_bins:      #Ieliek t_max pēdējā stabiņā
        i= n_bins - 1
    bin_skaits[i] += 1

#x ass vērtības stabiņiem
bin_centri = t_min+(np.arange(n_bins) + 0.5)*delta

# 3. Kvartiļu līniju īpašības
Q1, Q2, Q3 = np.percentile(t_d, [25, 50, 75]) #Izmantoju procentīless lai izveidotu kvartiles Q
kvartiles= [Q1, Q2, Q3]
Q_krasas= ["orange", "green", "red"]
Q_nosaukumi= [f"Q1 = {Q1:.1f}°C", f"Q2 = {Q2:.1f}°C", f"Q3 = {Q3:.1f}°C"]

# 4. Vizualizācija
fig, ax = plt.subplots(figsize=(12, 6))
fig.patch.set_facecolor("whitesmoke")
ax.set_facecolor("white")

# Histogrammas stabiņi
ax.bar(bin_centri, bin_skaits,
       width=delta* 0.95,    # neliela atstarpe starp stabiņiem
       color="cyan", alpha=0.6,
       edgecolor="Black", linewidth=0.3)

# Kvartiles vertikālās līnijas
for kv_val, krasa, nosaukums in zip(kvartiles, Q_krasas, Q_nosaukumi):
    ax.axvline(kv_val,
               color=krasa, linewidth=2,
               linestyle="--", zorder=4,
               label=nosaukums)

    # Teksts virs stabiņiem
    ax.text(kv_val + 0.3, bin_skaits.max() * 0.97,
            nosaukums.split("=")[0].strip(),   
            color=krasa, fontsize=8.5,
            fontweight="bold", rotation=90,
            va="top", zorder=5)

# Iekrāso starpkvartiļu amplitūdu Q3-Q1
ax.axvspan(Q1, Q3,
           alpha=0.08, color="cyan",
           zorder=1, label=f"Starpkva. amplitūda= {Q3-Q1:.1f}°C")


# 5. Grafika noformēšana

ax.set_xlabel("Temperatūra (°C)", color="black", fontsize=12, labelpad=10)
ax.set_ylabel("Dienu skaits", color="black", fontsize=12, labelpad=10)
ax.set_title("Daugavpils temperatūras histogramma",
             color="black", fontsize=14, fontweight="bold", pad=15)

ax.set_xlim(-30, t_d.max() + 1)
ax.tick_params(colors="black", labelsize=8)
for spine in ax.spines.values():
    spine.set_edgecolor("gray")

ax.grid(True, color="lightgray", linewidth=0.5,
        linestyle="--", alpha=0.8, zorder=0)

ax.legend(loc="upper left",
          facecolor="lightgray", edgecolor="gray",
          labelcolor="black", fontsize=8)

plt.tight_layout()
plt.savefig("daugavpils_hist.pdf", facecolor=fig.get_facecolor())
plt.show()
