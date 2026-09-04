# -*- coding: utf-8 -*-
"""Cari mapping fitur dgn oracle cepat: prediksi model .pkl ASLI pada baris test
(indeks split hanya bergantung pada y & seed, bukan nilai fitur)."""
import itertools
import numpy as np
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix

XLSX = r'C:\Users\ACER\Downloads\SURVEI SISTEM REKOMENDASI OLEH-OLEH1.xlsx'
KELAS = ['Fashion', 'Makanan Legendaris', 'Makanan Ringan', 'Souvenir']
CM_TGT = np.array([[8, 0, 1, 0], [0, 8, 2, 1], [0, 0, 11, 0], [0, 0, 0, 10]])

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

pipe = joblib.load(
    r'D:/Nabila/Personal Project/React_souvenir_recomendation/ai-model/models/model_rekomendasi_oleh_oleh.pkl')

idx = np.arange(len(df))
Xtr_idx, Xte_idx = train_test_split(idx, test_size=0.2, random_state=42, stratify=y)
y_te = y.iloc[Xte_idx]
print('ukuran test:', len(Xte_idx), '| support:', y_te.value_counts().to_dict())

usia_raw = df[C_USIA].str.strip()
akt_raw = df[C_AKT].str.strip()
bud_raw = df[C_BUD].str.strip()
kes_raw = df[C_KES].str.strip()
jk_raw = df[C_JK].str.strip().str.lower()  # kategori pkl: pria/wanita

def usia_map(u2635, u4655):
    m = {'< 20 tahun': 'Dewasa Muda', '20-25 tahun': 'Dewasa Muda',
         '26-35 tahun': u2635, '36-45 tahun': 'Dewasa',
         '46-55 tahun': u4655, '> 55 tahun': 'Dewasa Senior'}
    return usia_raw.map(m)

hits = []
combos_akt = [
    dict(zip(['Pekerja / Karyawan', 'Wirausaha / Wiraswasta / Pengusaha',
              'Freelance / Pekerja lepas', 'Ibu Rumah Tangga', 'Pensiun'], c))
    for c in itertools.product(['Pekerja', 'Lainnya'], ['Pekerja', 'Lainnya'],
                               ['Pekerja', 'Lainnya'], ['Lainnya', 'Belum Bekerja'],
                               ['Lainnya'])
]
combos_akt.append({'Pekerja / Karyawan': 'Pekerja', 'Wirausaha / Wiraswasta / Pengusaha': 'Pekerja',
                   'Freelance / Pekerja lepas': 'Pekerja', 'Ibu Rumah Tangga': 'Pekerja',
                   'Pensiun': 'Lainnya'})
akt_base = {'Belum Bekerja': 'Belum Bekerja'}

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

n = 0
for u2635, u4655 in itertools.product(['Dewasa Muda', 'Dewasa'], ['Dewasa', 'Dewasa Senior']):
    U = usia_map(u2635, u4655)
    for akt in combos_akt:
        A = akt_raw.map({**akt_base, **akt})
        if A.isna().any():
            continue
        for bud in combos_bud:
            B = bud_raw.map(bud)
            for kes in combos_kes:
                K = kes_raw.map(kes)
                X = pd.DataFrame({
                    C_JK: jk_raw, C_USIA: U, C_AKT: A, C_BUD: B,
                    C_PEN: df[C_PEN].str.strip().map(PEN_MAP), C_KES: K})
                n += 1
                yp = pipe.predict(X.iloc[Xte_idx])
                acc = accuracy_score(y_te, yp)
                if abs(acc - 0.90244) < 0.005:
                    cm = confusion_matrix(y_te, yp, labels=KELAS)
                    match = (cm == CM_TGT).all()
                    print(f'acc={acc:.4f} CM_match={match} | 2635={u2635} 4655={u4655} '
                          f'akt={akt} bud={bud} kes={kes}')
                    hits.append((match, u2635, u4655, akt, bud, kes))

print(f'total kombinasi diuji: {n}')
exact = [h for h in hits if h[0]]
print(f'kandidat akurasi: {len(hits)} | CM persis: {len(exact)}')
for e in exact:
    print('WINNER:', e[1:])
