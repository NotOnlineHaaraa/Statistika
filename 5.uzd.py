import pandas as pd
import numpy as np

# 1. Datu nolasīšana
df_d = pd.read_csv("Daugavpils_T.csv", sep="\t")
df_l = pd.read_csv("Liepaja_T.csv",    sep="\t")
t_d = df_d["temperature"].dropna().to_numpy() #izfiltrē tikai temperatūras kolonnas vērtības, izņemot tukšumus
t_l = df_l["temperature"].dropna().to_numpy()


def boxplot_stat(dati, nosaukums):
    print(f"\n{'='*50}")
    print(f"{nosaukums}")
    
    # Kārtošana un datu skaits
    sakartoti = np.sort(dati)
    N = len(sakartoti)
    print(f"  Datu skaits (N)   = {N}")

    # Kvartiles un starpkvartiļu amplitūda (IQR)
    Q1 = np.percentile(dati, 25)
    Q2 = np.percentile(dati, 50)   #mediāna
    Q3 = np.percentile(dati, 75)
    IQR = Q3 - Q1

    print(f"\n  Kvartiles:")
    print(f"Q1 = {Q1:8.3f}°C") #:8.3f ierobeo output uz 8 simboli kopā, no kuriem 3 aiz komata
    print(f"Q2 = {Q2:8.3f}°C  (mediāna)")
    print(f"Q3 = {Q3:8.3f}°C")
    print(f"IQR = {IQR:8.3f}°C")

    # Robezas (formula)
    robeža_d = Q1 - 1.5 * IQR
    robeža_u = Q3 + 1.5 * IQR

    print(f"\n 'Whisker' robežas (1.5 * IQR):")
    print(f"apakšējā = Q1 - 1.5 * IQR = {robeža_d:8.3f}°C")
    print(f"augšējā = Q3 + 1.5 * IQR = {robeža_u:8.3f}°C")

    # sakārto pie tuvākais datu punkta, kas vēl iekrīt robežās
    dati_iekšā = sakartoti[(sakartoti >= robeža_d) & (sakartoti <= robeža_u)]
    whisker_min = dati_iekšā.min()
    whisker_max = dati_iekšā.max()

    print(f"\n  'whisker' robežas faktiskās vērtības (tuvākais datu punkts):")
    print(f"robežu apakša = {whisker_min:8.3f}°C")
    print(f"robežu augša = {whisker_max:8.3f}°C")

    # Neiederošās vērtības ārpus 1.5xIQR
    outliers = sakartoti[(sakartoti < robeža_d) | (sakartoti > robeža_u)] #vai nu augšējā, vain nu apakšējā robeža
    print(f"\n Neiederošās (ārpus 1.5*IQR): {len(outliers)} vērtības")
    if len(outliers) > 0 and len(outliers) <= 20:
        print(f"{np.round(outliers, 2)}")
    elif len(outliers) > 20:
        print(f"min = {outliers.min():.2f}°C, max = {outliers.max():.2f}°C")

    # Papildus info par datiem
    print(f"\n  Papildus:")
    print(f"min (datos) = {sakartoti.min():8.3f} °C")
    print(f"max (datos) = {sakartoti.max():8.3f} °C")
    print(f"vidējā = {np.mean(dati):8.3f} °C")
    print(f"std = {np.std(dati, ddof=1):8.3f} °C")

    return dict(Q1=Q1, Q2=Q2, Q3=Q3, IQR=IQR,
                w_min=whisker_min, w_max=whisker_max,
                outliers=outliers)


# Pasniedz info par abām pilsētām
stat_d = boxplot_stat(t_d, "DAUGAVPILS")
stat_l = boxplot_stat(t_l, "LIEPĀJA")
