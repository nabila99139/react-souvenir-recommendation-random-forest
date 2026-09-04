# -*- coding: utf-8 -*-
"""Finalisasi: dari 54 kandidat akurasi 37/41, pilih yang feature_importances_
 hasil retrain == feature_importances_ .pkl asli."""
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
C_JK = 'Jenis Kelamin'
C_USIA = 'Berapa usia Anda saat ini?'
C_AKT = 'Apa aktifitas utama Anda saat ini?'
C_BUD = ('Menurut Anda berapa budget oleh-oleh yang pantas/sopan/layak untuk '
         'diberikan kepada Anda')
C_PEN = 'Siapa orang yang paling Anda harapkan untuk memberikan oleh-oleh kepada Anda?'
C_KES = 'Anda paling mengharapkan kesan seperti apa dari oleh-oleh tersebut?'

PEN_MAP = {
    'Keluarga': 'Keluarga', 'Pasangan': 'Pasangan',
    'Teman / Orang terdekat lainnya': 'Sosial', 'Diri Sendiri': 'Sosial',
    'Rekan kerja': 'Sosial', 'Atasan / bawahan di tempat kerja': 'Sosial',
    'Tetangga': 'Sosial', 'Kolega': 'Sosial',
}

df = pd.read_excel(XLSX)
df = df[df[TARGET_COL].isin(TARGET_MAP)].reset_index(drop=True)
y = df[TARGET_COL].map(TARGET_MAP)

pipe_prod = joblib.load(
    r'D:/Nabila/Personal Project/React_souvenir_recomendation/ai-model/models/model_rekomendasi_oleh_oleh.pkl')
FI_PROD = pipe_prod.steps[-1][1].feature_importances_

idx = np.arange(len(df))
idx_tr, idx_te = train_test_split(idx, test_size=0.2, random_state=42, stratify=y)
y_te = y.iloc[idx_te]

usia_raw = df[C_USIA].str.strip()
akt_raw = df[C_AKT].str.strip()
bud_raw = df[C_BUD].str.strip()
kes_raw = df[C_KES].str.strip()
jk_raw = df[C_JK].str.strip().str.lower()
pen_raw = df[C_PEN].str.strip()


def usia_map(u2635, u4655):
    return usia_raw.map({'< 20 tahun': 'Dewasa Muda', '20-25 tahun': 'Dewasa Muda',
                         '26-35 tahun': u2635, '36-45 tahun': 'Dewasa',
                         '46-55 tahun': u4655, '> 55 tahun': 'Dewasa Senior'})


combos_akt = [
    dict(zip(['Pekerja / Karyawan', 'Wirausaha / Wiraswasta / Pengusaha',
              'Freelance / Pekerja lepas', 'Ibu Rumah Tangga', 'Pensiun'], c))
    for c in list(itertools.product(['Pekerja', 'Lainnya'], repeat=4)) + [
        ('Pekerja', 'Pekerja', 'Pekerja', 'Pekerja', 'Lainnya')]
]
combos_bud = [
    dict(zip(['< Rp 20.000 individu', 'Rp 20.000 - Rp 50.000 individu',
              'Rp 50.000 - Rp 100.000 individu', '> Rp 100.000 individu',
              'Rp 50.000 - Rp 100.000 sharing', 'Rp 100.000 - 200.000 sharing',
              '> RP 200.000 sharing'], c))
    for c in itertools.product(['Murah'], ['Murah', 'Sedang'], ['Sedang'], ['Mahal'],
                               ['Murah', 'Sedang'], ['Sedang', 'Mahal'], ['Sedang', 'Mahal'])
]
combos_kes = [
    dict(zip(['Kasih sayang', 'Berbagi', 'Akrab', 'Unik', 'Seru-seruan aja',
              'Formal', 'Sopan santun', 'Formalitas'], c))
    for c in itertools.product(['Personal'], ['Santai', 'Personal'], ['Santai', 'Personal'],
                               ['Santai', 'Personal'], ['Santai'], ['Formal'], ['Formal'], ['Formal'])
]


def buat_X(u2635, u4655, akt, bud, kes):
    return pd.DataFrame({
        C_JK: jk_raw, C_USIA: usia_map(u2635, u4655),
        C_AKT: akt_raw.map({'Belum Bekerja': 'Belum Bekerja', **akt}),
        C_BUD: bud_raw.map(bud), C_PEN: pen_raw.map(PEN_MAP), C_KES: kes_raw.map(kes)})


def retrain(X):
    pre = ColumnTransformer([('cat', OneHotEncoder(handle_unknown='ignore'), list(X.columns))])
    pipe = Pipeline([('preprocessor', pre), ('classifier', RandomForestClassifier(
        n_estimators=300, criterion='gini', class_weight='balanced', random_state=42))])
    pipe.fit(X.iloc[idx_tr], y.iloc[idx_tr])
    return pipe


n = winners = 0
for u2635 in ['Dewasa Muda', 'Dewasa']:
    for u4655 in ['Dewasa', 'Dewasa Senior']:
        for akt in combos_akt:
            for bud in combos_bud:
                for kes in combos_kes:
                    X = buat_X(u2635, u4655, akt, bud, kes)
                    n += 1
                    yp = pipe_prod.predict(X.iloc[idx_te])
                    if accuracy_score(y_te, yp) < 0.9024:
                        continue
                    p2 = retrain(X)
                    fi = p2.steps[-1][1].feature_importances_
                    if np.allclose(fi, FI_PROD, atol=1e-7):
                        winners += 1
                        cm = confusion_matrix(y_te, p2.predict(X.iloc[idx_te]), labels=KELAS)
                        print('WINNER FI cocok:')
                        print('  usia: 26-35 ->', u2635, '| 46-55 ->', u4655)
                        print('  aktivitas:', akt)
                        print('  budget:', bud)
                        print('  kesan:', kes)
                        print('  CM retrain:'); print(cm)
print(f'diuji {n} | winner: {winners}')
