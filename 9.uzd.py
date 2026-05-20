import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import scipy.stats as stats
from scipy.integrate import quad

# 1. x ass sagatavošana 
x = np.linspace(-4, 4, 250) #papildus diapzons datiem lai nodroßinåtu ka nekas netiek nocirsts


nu_vertibas = [1, 2, 5, 30] #brīvības pakāpes 'nu' lai salīdzinātu
krasas = ["red", "orange", "blue", "purple"]
tag = [f"v = {nu}" for nu in nu_vertibas]

# 2. Grafiku zīmēšana (PDF un CDF vienā plot)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
fig.patch.set_facecolor("whitesmoke")

#Asu un fona noformējums 
for ax in [ax1, ax2]:
    ax.set_facecolor("white")
    ax.grid(True, color="darkgray", linewidth=0.6, linestyle="--", alpha=0.7)
    ax.tick_params(colors="black", labelsize=9)
    for spine in ax.spines.values():
        spine.set_edgecolor("darkgray")

# 3. Zīmēšana katrai brīvības pakāpei 'nu'
for nu, krasa, tag in zip(nu_vertibas, krasas, tag):
    #PDF 
    pdf_y = stats.t.pdf(x, df=nu)
    ax1.plot(x, pdf_y, color=krasa, linewidth=1.8, label=tag, zorder=3)
    
    #CDF
    cdf_y = [quad(lambda t: stats.t.pdf(t, df=nu), -np.inf, xi)[0] for xi in x]  # Katram x punktam integrējam PDF no -bezgalības līdz x(i)
    ax2.plot(x, cdf_y, color=krasa, linewidth=1.8, label=tag, zorder=3)
    
    print(f"Aprēķināts sadalījums pakāpei: {tag}")

# 4. Gausa sadalījums kā robežgadījums (v -> bezgalība)
gauss_pdf = stats.norm.pdf(x, loc=0, scale=1)
#Aprēķinu Gausa CDF integrējot PDF no -bezgalības līdz x(i)
gauss_cdf = [quad(lambda t: stats.norm.pdf(t, loc=0, scale=1), -np.inf, xi)[0] for xi in x]

#Pievienoju Gausa līknes lai salīdznātu
ax1.plot(x, gauss_pdf, color="black", linewidth=2, linestyle="--", label="Gausa", zorder=4)
ax2.plot(x, gauss_cdf, color="black", linewidth=2, linestyle="--", label="Gausa", zorder=4)

# 5. Grafiku noformējums
#PDF grafiks
ax1.set_xlabel("t", labelpad=10)
ax1.set_ylabel("Varbūtības blīvums  f(t)", labelpad=10)
ax1.set_title("Stjūdenta sadalījuma blīvuma funkcija (PDF)", 
             color="black", fontsize=12, fontweight="bold", pad=15)
ax1.set_ylim(0, 0.45)
ax1.legend(loc="upper right", facecolor="white", edgecolor="darkgray", labelcolor="black", fontsize=9)

#CDF grafiks
ax2.set_xlabel("t", labelpad=10)
ax2.set_ylabel("Kumulatīvā varbūtība  P(T ≤ t)", labelpad=10)
ax2.set_title("Stjūdenta sadalījuma funkcija", 
             color="black", fontsize=12, fontweight="bold", pad=15)
ax2.set_ylim(0, 1.05)
ax2.legend(loc="lower right", facecolor="white", edgecolor="darkgray", labelcolor="black", fontsize=9)


# 6. Saglabāšana un attēlošana pēc Tava parauga
plt.tight_layout()
plt.savefig("studenta_vs_gausa.pdf", facecolor=fig.get_facecolor())
plt.show()