# -*- coding: utf-8 -*-
"""Perbandingan Random Forest vs model pembanding pada dataset survei TA.

Pemakaian: python bandingkan_model.py <path_csv_google_sheets>
Pipeline identik dengan model produksi (OneHotEncoder handle_unknown=ignore,
split 80:20 stratified, random_state=42) agar perbandingan adil.
Validasi: akurasi RF harus ~0.9024 (37/41). Jika tidak, kolom/label tidak cocok.
"""
import sys
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                             f1_score, confusion_matrix)

KELAS = ['Fashion', 'Makanan Legendaris', 'Makanan Ringan', 'Souvenir']

# kolom fitur sesuai header Google Form (prefix match)
FITUR_MAP = {
    'Jenis Kelamin': 'Jenis Kelamin',
    'usia': 'Berapa usia Anda saat ini?',
    'aktifitas': 'Apa aktifitas utama Anda saat ini?',
    'budget': 'Menurut Anda berapa budget',
    'penerima': 'Siapa orang yang paling Anda harapkan',
    'kesan': 'Anda paling mengharapkan kesan',
}


def cari_kolom(df, prefix):
    for c in df.columns:
        if c.strip().lower().startswith(prefix.lower()):
            return c
    return None


def main(csv_path):
    df = pd.read_csv(csv_path)
    print(f'CSV: {csv_path} | {len(df)} baris, {len(df.columns)} kolom')
    print('Kolom:', list(df.columns))

    fitur = {}
    for key, prefix in FITUR_MAP.items():
        col = cari_kolom(df, prefix)
        if col is None:
            sys.exit(f'ERROR: kolom fitur "{key}" (prefix "{prefix}") tidak ditemukan')
        fitur[key] = col

    # kolom target: nilai mayoritas termasuk 4 kelas
    target = None
    for c in df.columns:
        vals = df[c].dropna().astype(str).str.strip()
        if len(vals) and vals.isin(KELAS).mean() > 0.9:
            target = c
            break
    if target is None:
        sys.exit('ERROR: kolom target (nilai Fashion/Makanan Legendaris/'
                 'Makanan Ringan/Souvenir) tidak ditemukan')
    print(f'Target: "{target}" | distribusi: {df[target].value_counts().to_dict()}')

    X = df[[fitur[k] for k in FITUR_MAP]].astype(str)
    y = df[target].astype(str).str.strip()

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y)
    print(f'Train: {len(X_train)} | Test: {len(X_test)}')

    def buat_pipeline(clf):
        pre = ColumnTransformer(
            [('cat', OneHotEncoder(handle_unknown='ignore'), list(X.columns))])
        return Pipeline([('preprocessor', pre), ('classifier', clf)])

    model_dict = {
        'Random Forest': RandomForestClassifier(
            n_estimators=300, criterion='gini',
            class_weight='balanced', random_state=42),
        'Decision Tree': DecisionTreeClassifier(random_state=42),
        'Naive Bayes': GaussianNB(),
        'K-Nearest Neighbor': KNeighborsClassifier(n_neighbors=5),
        'Support Vector Machine': SVC(random_state=42),
        'Logistic Regression': LogisticRegression(max_iter=5000, random_state=42),
    }

    hasil = {}
    for nama, clf in model_dict.items():
        pipe = buat_pipeline(clf)
        pipe.fit(X_train, y_train)
        y_pred = pipe.predict(X_test)
        hasil[nama] = {
            'akurasi': accuracy_score(y_test, y_pred),
            'presisi_w': precision_score(y_test, y_pred, average='weighted', zero_division=0),
            'recall_w': recall_score(y_test, y_pred, average='weighted', zero_division=0),
            'f1_w': f1_score(y_test, y_pred, average='weighted', zero_division=0),
            'cm': confusion_matrix(y_test, y_pred, labels=KELAS),
        }

    print('\n=== HASIL PERBANDINGAN (data uji 41 baris) ===')
    print(f"{'Model':<24}{'Akurasi':>9}{'Presisi':>9}{'Recall':>9}{'F1':>9}")
    for nama, m in hasil.items():
        print(f"{nama:<24}{m['akurasi']:>9.4f}{m['presisi_w']:>9.4f}"
              f"{m['recall_w']:>9.4f}{m['f1_w']:>9.4f}")

    ak_rf = hasil['Random Forest']['akurasi']
    if abs(ak_rf - 0.9024) > 0.001:
        print(f'\n[PERINGATAN] akurasi RF {ak_rf:.4f} != 0.9024 - '
              'pipeline/label mungkin tidak identik dgn model laporan!')
    else:
        print('\n[OK] akurasi RF mereproduksi hasil laporan (0.9024).')

    for nama, m in hasil.items():
        print(f'\nConfusion matrix {nama} (urutan {KELAS}):')
        print(m['cm'])

    out = pd.DataFrame({n: {'Akurasi': m['akurasi'], 'Presisi': m['presisi_w'],
                            'Recall': m['recall_w'], 'F1-Score': m['f1_w']}
                        for n, m in hasil.items()}).T
    out.to_csv('hasil_perbandingan_model.csv', float_format='%.4f')
    print('\nTersimpan: hasil_perbandingan_model.csv')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('Pemakaian: python bandingkan_model.py <path_csv>')
    main(sys.argv[1])
