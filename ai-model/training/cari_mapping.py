# -*- coding: utf-8 -*-
"""Cari raw->kanonik mapping yang mereproduksi model RF laporan (90,24%, CM asli).

Oracle:
- akurasi 0.9024 (37/41), support F9/ML11/MR11/S10
- confusion matrix F=[8,0,1,0] ML=[0,8,2,1] MR=[0,0,11,0] S=[0,0,0,10]
- feature_importances_ dari .pkl produksi
"""
import itertools
import numpy as np
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

XLSX = r'C:\Users\ACER\Downloads\SURVEI SISTEM REKOMENDASI OLEH-OLEH1.xlsx'
KELAS = ['Fashion', 'Makanan Legendaris', 'Makanan Ringan', 'Souvenir']

TARGET_MAP = {
    'Fashion (misal: baju, celana, sepatu)': 'Fashion',
    'Makanan Legendaris': 'Makanan Legendaris',
    'Makanan ringan sharing': 'Makanan Ringan',
    'Makanan Awet / Kering yang bisa disimpan lama (misal: kering tempe)': 'Makanan Ringan',
    'Camilan yang sedang viral (tidak harus makanan khas setempat)': 'Makanan Ringan',
    'Minuman seduh (misal: teh racikan tertentu, kopi bubuk)': 'Makanan Ringan',
    'Dekorasi / pajangan (misal: vas, guci, barang lain yang ditujukan untuk koleksi)': 'Souvenir',
    'Souvenir / pernak pernik kecil (misal: gantungan kunci, jepit rambut, gelang)': 'Souvenir',
    'Barang kebutuhan sehari-hari (tidak harus khas; misal: botol minum, alat makan)': 'Souvenir',
}
TARGET_COL = ('Anda akan lebih senang jika oleh-oleh yang diberikan kepada Anda '
              'adalah dalam kategori apa?')
FITUR = ['Jenis Kelamin', 'Berapa usia Anda saat ini?', 'Apa aktifitas utama Anda saat ini?',
         'Menurut Anda berapa budget oleh-oleh yang pantas/sopan/layak untuk diberikan kepada Anda',
         'Siapa orang yang paling Anda harapkan untuk memberikan oleh-oleh kepada Anda?',
         'Anda paling mengharapkan kesan seperti apa dari oleh-oleh tersebut?']

PENERIMA_MAP = {
    'Keluarga': 'Keluarga', 'Pasangan': 'Pasangan',
    'Teman / Orang terdekat lainnya': 'Sosial', 'Diri Sendiri': 'Sosial',
    'Rekan kerja': 'Sosial', 'Atasan / bawahan di tempat kerja': 'Sosial',
    'Tetangga': 'Sosial', 'Kolega': 'Sosial',
}

# varian ambigu
USIA_2635 = ['Dewasa Muda', 'Dewasa']
USIA_4655 = ['Dewasa', 'Dewasa Senior']
AKTIVITAS_VARIAN = [
    {'Pekerja / Karyawan': 'Pekerja', 'Belum Bekerja': 'Belum Bekerja',
     'Wirausaha / Wiraswasta / Pengusaha': 'Lainnya', 'Freelance / Pekerja lepas': 'Lainnya',
     'Ibu Rumah Tangga': 'Lainnya', 'Pensiun': 'Lainnya'},
    {'Pekerja / Karyawan': 'Pekerja', 'Belum Bekerja': 'Belum Bekerja',
     'Wirausaha / Wiraswasta / Pengusaha': 'Pekerja', 'Freelance / Pekerja lepas': 'Pekerja',
     'Ibu Rumah Tangga': 'Lainnya', 'Pensiun': 'Lainnya'},
    {'Pekerja / Karyawan': 'Pekerja', 'Belum Bekerja': 'Belum Bekerja',
     'Wirausaha / Wiraswasta / Pengusaha': 'Pekerja', 'Freelance / Pekerja lepas': 'Pekerja',
     'Ibu Rumah Tangga': 'Belum Bekerja', 'Pensiun': 'Lainnya'},
    {'Pekerja / Karyawan': 'Pekerja', 'Belum Bekerja': 'Belum Bekerja',
     'Wirausaha / Wiraswasta / Pengusaha': 'Lainnya', 'Freelance / Pekerja lepas': 'Pekerja',
     'Ibu Rumah Tangga': 'Lainnya', 'Pensiun': 'Lainnya'},
]
BUDGET_VARIAN = [
    # (a) <50rb Murah, 50-100 Sedang, sisanya Mahal (band langsung)
    {'< Rp 20.000 individu': 'Murah', 'Rp 20.000 - Rp 50.000 individu': 'Murah',
     'Rp 50.000 - Rp 100.000 individu': 'Sedang', '> Rp 100.000 individu': 'Mahal',
     'Rp 50.000 - Rp 100.000 sharing': 'Sedang', 'Rp 100.000 - 200.000 sharing': 'Mahal',
     '> RP 200.000 sharing': 'Mahal'},
    # (b) sharing dibagi dua (per orang): 50-100 sharing->Murah, 100-200->Sedang/Murah
    {'< Rp 20.000 individu': 'Murah', 'Rp 20.000 - Rp 50.000 individu': 'Murah',
     'Rp 50.000 - Rp 100.000 individu': 'Sedang', '> Rp 100.000 individu': 'Mahal',
     'Rp 50.000 - Rp 100.000 sharing': 'Murah', 'Rp 100.000 - 200.000 sharing': 'Sedang',
     '> RP 200.000 sharing': 'Sedang'},
    # (c) 20-50 dianggap Sedang
    {'< Rp 20.000 individu': 'Murah', 'Rp 20.000 - Rp 50.000 individu': 'Sedang',
     'Rp 50.000 - Rp 100.000 individu': 'Sedang', '> Rp 100.000 individu': 'Mahal',
     'Rp 50.000 - Rp 100.000 sharing': 'Sedang', 'Rp 100.000 - 200.000 sharing': 'Mahal',
     '> RP 200.000 sharing': 'Mahal'},
]
KESAN_VARIAN = [
    {'Kasih sayang': 'Personal', 'Berbagi': 'Santai', 'Akrab': 'Santai',
     'Unik': 'Santai', 'Seru-seruan aja': 'Santai', 'Formal': 'Formal',
     'Sopan santun': 'Formal', 'Formalitas': 'Formal'},
    {'Kasih sayang': 'Personal', 'Berbagi': 'Santai', 'Akrab': 'Santai',
     'Unik': 'Personal', 'Seru-seruan aja': 'Santai', 'Formal': 'Formal',
     'Sopan santun': 'Formal', 'Formalitas': 'Formal'},
]

pipe_prod = joblib.load(
    r'D:/Nabila/Personal Project/React_souvenir_recomendation/ai-model/models/model_rekomendasi_oleh_oleh.pkl')
FI_PROD = pipe_prod.steps[-1][1].feature_importances_

df = pd.read_excel(XLSX)
df = df[df[TARGET_COL].isin(TARGET_MAP)].copy()
df['_y'] = df[TARGET_COL].map(TARGET_MAP)
print(f'baris setelah drop: {len(df)} | distribusi: {df["_y"].value_counts().to_dict()}')


def usia_map(v, u2635, u4655):
    if v in ('< 20 tahun', '20-25 tahun'):
        return 'Dewasa Muda'
    if v == '26-35 tahun':
        return u2635
    if v in ('36-45 tahun',):
        return 'Dewasa'
    if v == '46-55 tahun':
        return u4655
    return 'Dewasa Senior'  # > 55


def latih_rf(X, y):
    pre = ColumnTransformer([('cat', OneHotEncoder(handle_unknown='ignore'), list(X.columns))])
    pipe = Pipeline([('preprocessor', pre), ('classifier', RandomForestClassifier(
        n_estimators=300, criterion='gini', class_weight='balanced', random_state=42))])
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    pipe.fit(Xtr, ytr)
    yp = pipe.predict(Xte)
    return pipe, yte, yp


best = []
for u2635, u4655, akt_i, bud_i, kes_i in itertools.product(
        USIA_2635, USIA_4655, range(len(AKTIVITAS_VARIAN)),
        range(len(BUDGET_VARIAN)), range(len(KESAN_VARIAN))):
    akt, bud, kes = AKTIVITAS_VARIAN[akt_i], BUDGET_VARIAN[bud_i], KESAN_VARIAN[kes_i]
    X = pd.DataFrame({
        'jk': df['Jenis Kelamin'].str.strip(),
        'usia': df['Berapa usia Anda saat ini?'].map(lambda v: usia_map(v, u2635, u4655)),
        'akt': df[FITUR[2]].map(akt),
        'bud': df[FITUR[3]].map(bud),
        'pen': df[FITUR[4]].map(PENERIMA_MAP),
        'kes': df[FITUR[5]].map(kes),
    })
    if X.isna().any().any():
        continue
    y = df['_y']
    pipe, yte, yp = latih_rf(X, y)
    acc = accuracy_score(yte, yp)
    if abs(acc - 0.9024) > 1e-9:
        continue
    cm = confusion_matrix(yte, yp, labels=KELAS)
    CM_TGT = np.array([[8, 0, 1, 0], [0, 8, 2, 1], [0, 0, 11, 0], [0, 0, 0, 10]])
    fi = pipe.steps[-1][1].feature_importances_
    fi_match = np.allclose(fi, FI_PROD, atol=1e-6)
    tag = 'FI=COCOK' if fi_match else 'fi beda'
    print(f'HIT acc={acc:.4f} usia2635={u2635} usia4655={u4655} '
          f'akt={akt_i} bud={kes_i and bud_i}({bud_i}) kes={kes_i} | {tag}')
    print(cm)
    best.append((fi_match, u2635, u4655, akt_i, bud_i, kes_i, X.copy(), y))

if not best:
    print('\nTidak ada kombinasi yang mengenai 0.9024. Perlu perluasan varian.')
else:
    exact = [b for b in best if b[0]]
    print(f'\n{len(best)} kandidat akurasi cocok; {len(exact)} dgn feature importance cocok.')
