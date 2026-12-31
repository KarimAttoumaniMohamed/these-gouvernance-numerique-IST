"""R² descriptif effectifs/pays sur site (IGF) en retirant une édition à la fois.
Usage : python sensibilite_r2_igf.py DSGM_v024/stages/v022/results/onsite_same_scope_pairs.csv"""
import sys, pandas as pd
x = pd.read_csv(sys.argv[1])
r2 = lambda z: z.onsite_participants.corr(z.countries_onsite) ** 2
print("7 éditions :", round(r2(x), 4))
for a in x.year:
    print("sans", a, ":", round(r2(x[x.year != a]), 4))
