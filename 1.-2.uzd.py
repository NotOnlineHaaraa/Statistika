

import pandas as pd
import numpy as np


# Datu ielāde


df_d = pd.read_csv("Daugavpils_T.csv", sep="\t")
df_l = pd.read_csv("Liepaja_T.csv", sep="\t")

print("=" * 60)
print("DAUGAVPILS - pirmās 5 rindas:")
print(df_d.head())
print("\nKolonnas:", df_d.columns.tolist())

print("\nLIEPĀJA - pirmās 5 rindas:")
print(df_l.head())
print("\nKolonnas:", df_l.columns.tolist())

TEMP_COL = "temperature"   

t_d = df_d[TEMP_COL].dropna()
t_l = df_l[TEMP_COL].dropna()

print("\n" + "=" * 60)
print(f"Dati: Daugavpils {len(t_d)} mēneši, Liepāja {len(t_l)} mēneši")



# 1. Uzdevums

print("\n" + "=" * 60)
print("UZDEVUMS 1: KURA PILSĒTA IR SILTĀKA?")
print("=" * 60)

# Vidējā temperatūra (pandas)
videja_d = t_d.mean()
videja_l = t_l.mean()

print(f"\n Vidējā temperatūra (pandas .mean()):")
print(f"   Daugavpils : {videja_d:.4f} °C")
print(f"   Liepāja    : {videja_l:.4f} °C")

if videja_l > videja_d:
    starpiba = videja_l - videja_d
    print(f"   → Liepāja ir SILTĀKA par {starpiba:.4f} °C pēc vidējās temperatūras.")
else:
    starpiba = videja_d - videja_l
    print(f"   → Daugavpils ir SILTĀKA par {starpiba:.4f} °C pēc vidējās temperatūras.")

# Mediāna
mediana_d = t_d.median()
mediana_l = t_l.median()

print(f"\nMediāna (pandas .median()):")
print(f"   Daugavpils : {mediana_d:.4f} °C")
print(f"   Liepāja    : {mediana_l:.4f} °C")

if mediana_l > mediana_d:
    starpiba_m = mediana_l - mediana_d
    print(f" -> Liepāja ir SILTĀKA par {starpiba_m:.4f} °C pēc mediānas.")
else:
    starpiba_m = mediana_d - mediana_l
    print(f" -> Daugavpils ir SILTĀKA par {starpiba_m:.4f} °C pēc mediānas.")

# --- 2c. Pamatojums ---
print("""
Ja vidējā un mediāna rāda vienādu rezultātu tad secinājums ir uzticams.
Ja tās nesakrīt, tad viens no sadalījumiem ir asimetrisks 
(piemēram, ir kādi ļoti silti vai auksti mēneši, kas ietekmē vidējo, bet ne mediānu).
""")



# 2. Uzdevums pandas VS numpy 

print("=" * 60)
print("UZDEVUMS 2: pandas vs numpy SALĪDZINĀJUMS")
print("=" * 60)

# Pārveidojam uz numpy masīviem
arr_d = t_d.to_numpy()
arr_l = t_l.to_numpy()

# Vidējā
pd_mean_d  = t_d.mean()             # pandas
np_mean_d  = np.mean(arr_d)         # numpy

pd_mean_l  = t_l.mean()
np_mean_l  = np.mean(arr_l)

print("\n VIDĒJĀ TEMPERATŪRA:")
print(f"{'':20s} {'pandas':>18s} {'numpy':>18s} {'starpība':>18s}")
print("-" * 60)
print(f"{'Daugavpils':20s} {pd_mean_d:>18.10f}  {np_mean_d:>18.10f} "
      f"{abs(pd_mean_d - np_mean_d):>18.2e}")
print(f"{'Liepāja':20s} {pd_mean_l:>18.10f}  {np_mean_l:>18.10f} "
      f"{abs(pd_mean_l - np_mean_l):>18.2e}")

# Standartnovirze

pd_std_d_ddof1 = t_d.std(ddof=1)          
pd_std_d_ddof0 = t_d.std(ddof=0)          # pandas ar ddof=0

np_std_d_ddof0 = np.std(arr_d)           
np_std_d_ddof1 = np.std(arr_d, ddof=1)    # numpy ar ddof=1

pd_std_l_ddof1 = t_l.std(ddof=1)
pd_std_l_ddof0 = t_l.std(ddof=0)
np_std_l_ddof0 = np.std(arr_l)
np_std_l_ddof1 = np.std(arr_l, ddof=1)

print("\n STANDARTNOVIRZE:")
print(f"{'':20s} {'pandas ddof=1':>16s}  {'pandas ddof=0':>16s}  "
      f"{'numpy  ddof=0':>16s}  {'numpy  ddof=1':>16s}")
print("-" * 88)
print(f"{'Daugavpils':20s} {pd_std_d_ddof1:>16.10f}  {pd_std_d_ddof0:>16.10f}  "
      f"{np_std_d_ddof0:>16.10f}  {np_std_d_ddof1:>16.10f}")
print(f"{'Liepāja':20s} {pd_std_l_ddof1:>16.10f}  {pd_std_l_ddof0:>16.10f}  "
      f"{np_std_l_ddof0:>16.10f}  {np_std_l_ddof1:>16.10f}")

# Atšķirība
print("\n" + "=" * 60)
print("ANALĪZE: VAI IR ATŠĶIRĪBAS?")
print("=" * 60)

print("""

VIDĒJĀ TEMPERATŪRA 

pandas .mean() un numpy np.mean() izmanto summa / n.
      
Atšķirība ir tikai peldošā komata noapaļošanā 

Vidējai temperatūrai atšķirību NAV (vai tā ir maznozīmīga precizitātes kļūda).""")
print("\n" + "=" * 60)
print("""STANDARTNOVIRZE")

Formula ar ddof=0 (ģenerālkopas std):    
 \(\sigma \)  = sqrt( Σ(xᵢ - x(vid))² / N ) 

Formula ar ddof=1 (izlases std, Bessel korekcija):  
s = sqrt( Σ(xᵢ - x̄)² / (N-1) )  

pandas ddof=1 dod LIELĀKU vērtību (dalīts ar N-1, nevis N). 

""")

n_d = len(arr_d)
n_l = len(arr_l)
print(f"  Daugavpils N = {n_d}")
print(f"  Liepāja    N = {n_l}")
print(f"\n  Daugavpils: std(ddof=1) / std(ddof=0) = "
      f"{pd_std_d_ddof1 / np_std_d_ddof0:.6f}  (jābūt = sqrt(N/(N-1)) = {np.sqrt(n_d/(n_d-1)):.6f})")
print(f"  Liepāja:    std(ddof=1) / std(ddof=0) = "
      f"{pd_std_l_ddof1 / np_std_l_ddof0:.6f}  (jābūt = sqrt(N/(N-1)) = {np.sqrt(n_l/(n_l-1)):.6f})")

print("""
Kura metode ir precīzāka?

ddof=1 (pandas) ir statistiski pareizāks,
ja dati ir izvēlēti no lielākas ģenerālkopas, kad vēlies vispārināt.

ddof=0 (numpy) ir pareizs tikai tad, ja dati ir visa ģenerālkopa
(analizējam precīzi tikai tos gadus,
kas mūs interesē, un nevēlamies vispārināt).

Par cik mēs pētam klimata izmaiņas, pandas ir precīzāka izvēle.
""")

print("=" * 60)
print("Lai pandas un numpy sakristu:")
print("""
Lai numpy un pandas vērtības sakristu,
jānorāda vienāds ddof parametrs:

np.std(arr, ddof=1) == df["temperature"].std()        
vai
np.std(arr) == df["temperature"].std(ddof=0)  
""")


print("=" * 60)
print("Pierādijums:")


check_d_a = np.isclose(np.std(arr_d, ddof=1), t_d.std(ddof=1))
check_d_b = np.isclose(np.std(arr_d, ddof=0), t_d.std(ddof=0))
check_d_c = np.isclose(np.std(arr_d),          t_d.std())       

print(f"\n  np.std(arr_d, ddof=1) == t_d.std(ddof=1)  -> {check_d_a}  True")
print(f"  np.std(arr_d, ddof=0) == t_d.std(ddof=0)  ->  {check_d_b}  True")
print(f"  np.std(arr_d) == t_d.std() -> {check_d_c}" f"({'True' if check_d_c else 'False'})")
