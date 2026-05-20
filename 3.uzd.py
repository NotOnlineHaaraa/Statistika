
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches


# 1. Datu nolasīšana

df_d = pd.read_csv("Daugavpils_T.csv", sep="\t")
t_d  = df_d["temperature"].dropna().to_numpy()

# 2. Varbūtību sadalijuma aprēķins ar np.histogram

skaits, robezas = np.histogram(t_d, bins=100, density=True)

bin_platums = robezas[1] - robezas[0]

cdf = np.cumsum(skaits) * bin_platums

x = robezas[:-1] + bin_platums / 2 #x ass


# 3. Procentīļi ar np.percentile

procentili = [10, 25, 50, 75, 90]
krasas = ["red", "orange", "green", "blue", "purple"]
tag = ["P10", "P25", "P50 (mediāna)", "P75", "P90"]

p_vertibas = np.percentile(t_d, procentili)

print("=" * 50)
print("Daugavpils temperatūras procentiļi:")

for p, v in zip(procentili, p_vertibas):
    print(f"  P{p:2d} = {v:7.3f} °C")



# 4. Zīmēšana

fig,ax = plt.subplots(figsize=(11, 6))
fig.patch.set_facecolor("whitesmoke")
ax.set_facecolor("white")

# Sadalijuma līnija
ax.plot(x, cdf,
        color="cyan", linewidth=2.5,
        label="CDF", zorder=3)

# Laukums zem līnijas
ax.fill_between(x, cdf,
                alpha=0.15, color="cyan", zorder=2)

#Procentiļu atzīmes
for p_val, krasa, etiķ in zip(p_vertibas, krasas, tag):
    #x ass līdz līnijai
    cdf_y = np.interp(p_val, x, cdf) #Varbūtības vērtība pie procentiļa

    ax.vlines(p_val, 0, cdf_y,
              colors=krasa, linewidth=1.4,
              linestyles="--", alpha=0.85, zorder=4)

    #y ass līdz līnijai
    ax.hlines(cdf_y, ax.get_xlim()[0] if ax.get_xlim()[0] < p_val else -35, p_val,
              colors=krasa, linewidth=1.4,
              linestyles=":", alpha=0.85, zorder=4) 

    # Krustpunktā
    ax.scatter(p_val, cdf_y,
               color=krasa, s=60, zorder=5)

    # Atzīme
    ax.annotate(
        f"{etiķ}\n{p_val:.1f} °C",
        xy=(p_val, cdf_y),
        xytext=(p_val + 0.6, cdf_y - 0.07),
        color=krasa,
        fontsize=8,
        fontweight="bold",
        arrowprops=dict(arrowstyle="-", color=krasa, lw=0.8),
        zorder=6
    )


teksts = {
    "color": "black",
    "fontsize": 10
}

#Grafika noformēšana
ax.set_xlabel("Temperatūra (°C)", labelpad=10)
ax.set_ylabel("Kumulatīvā varbūtība  P(T ≤ t)", labelpad=10)
ax.set_title("Daugavpils temperatūras sadalījuma funkcija (cdf)",
             color="black", fontsize=12, fontweight="bold", pad=15)

ax.tick_params(colors="black", labelsize=9)
for spine in ax.spines.values():
    spine.set_edgecolor("darkgray")

ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"{y:.1f}"))
ax.set_ylim(0, 1.05)
ax.set_xlim(-30, t_d.max()+1) #lai padarītugrafiku visuāli pievilcīgāku ar mazāk 'dead space'
ax.grid(True, color="darkgray", linewidth=0.6, linestyle="--", alpha=0.7)


cdf_handle = mpatches.Patch(color="cyan", label="CDF")
p_handles  = [mpatches.Patch(color=k, label=e)
              for k, e in zip(krasas, tag)]
ax.legend(handles=[cdf_handle] + p_handles,
          loc="lower right",
          facecolor="white", edgecolor="darkgray",
          labelcolor="black", fontsize=8)

plt.tight_layout()
plt.savefig("daugavpils_cdf.pdf", facecolor=fig.get_facecolor())
plt.show()
