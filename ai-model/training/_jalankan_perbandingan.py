# -*- coding: utf-8 -*-
"""Replikasi persis notebook Random_Forest_27_Agustus_2026 (1).ipynb,
lalu bandingkan 6 model pada split & preprocessor yang sama."""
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
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

XLSX = r'C:/Users/ACER/Downloads/SURVEI SISTEM REKOMENDASI OLEH-OLEH1.xlsx'

# ===== cell 1-2: baca & pilih kolom =====
df = pd.read_excel(XLSX)
df = df[[
    "Jenis Kelamin",
    "Berapa usia Anda saat ini?",
    "Apa aktifitas utama Anda saat ini?",
    "Menurut Anda berapa budget oleh-oleh yang pantas/sopan/layak untuk diberikan kepada Anda",
    "Siapa orang yang paling Anda harapkan untuk memberikan oleh-oleh kepada Anda?",
    "Anda paling mengharapkan kesan seperti apa dari oleh-oleh tersebut?",
    "Anda akan lebih senang jika oleh-oleh yang diberikan kepada Anda adalah dalam kategori apa?"
]]
df = df.dropna()
target = "Anda akan lebih senang jika oleh-oleh yang diberikan kepada Anda adalah dalam kategori apa?"
counts = df[target].value_counts()
df = df[df[target].isin(counts[counts > 3].index)].copy()

def simplify_category(cat):
    if 'Makanan Legendaris' in cat:
        return 'Makanan Legendaris'
    elif ('Makanan ringan' in cat or 'Camilan' in cat or 'Makanan Awet' in cat
          or 'Bumbu' in cat or 'Minuman' in cat):
        return 'Makanan Ringan'
    elif 'Fashion' in cat:
        return 'Fashion'
    else:
        return 'Souvenir'

def simplify_age(age):
    if age in ["< 20 tahun", "20-25 tahun"]:
        return "Dewasa Muda"
    elif age in ["26-35 tahun"]:
        return "Dewasa"
    else:
        return "Dewasa Senior"

def simplify_activity(activity):
    if activity in ["Pekerja / Karyawan", "Wirausaha / Wiraswasta / Pengusaha", "Freelance / Pekerja lepas"]:
        return "Pekerja"
    elif activity == "Belum Bekerja":
        return "Belum Bekerja"
    else:
        return "Lainnya"

def simplify_receiver(receiver):
    if receiver in ["Keluarga"]:
        return "Keluarga"
    elif receiver in ["Pasangan"]:
        return "Pasangan"
    else:
        return "Sosial"

def simplify_budget(budget):
    if budget in ["< Rp 20.000 individu", "Rp 20.000 - Rp 50.000 individu"]:
        return "Murah"
    elif budget in ["Rp 50.000 - Rp 100.000 individu", "Rp 50.000 - Rp 100.000 sharing"]:
        return "Sedang"
    else:
        return "Mahal"

def simplify_impression(kesan):
    if kesan in ["Akrab", "Kasih sayang", "Berbagi", "Unik"]:
        return "Personal"
    elif kesan in ["Sopan santun", "Formal", "Formalitas"]:
        return "Formal"
    elif kesan == "Seru-seruan aja":
        return "Santai"
    else:
        return "Lainnya"

df["Berapa usia Anda saat ini?"] = df["Berapa usia Anda saat ini?"].apply(simplify_age)
df["Apa aktifitas utama Anda saat ini?"] = df["Apa aktifitas utama Anda saat ini?"].apply(simplify_activity)
df["Siapa orang yang paling Anda harapkan untuk memberikan oleh-oleh kepada Anda?"] = \
    df["Siapa orang yang paling Anda harapkan untuk memberikan oleh-oleh kepada Anda?"].apply(simplify_receiver)
df["Menurut Anda berapa budget oleh-oleh yang pantas/sopan/layak untuk diberikan kepada Anda"] = \
    df["Menurut Anda berapa budget oleh-oleh yang pantas/sopan/layak untuk diberikan kepada Anda"].apply(simplify_budget)
df["Anda paling mengharapkan kesan seperti apa dari oleh-oleh tersebut?"] = \
    df["Anda paling mengharapkan kesan seperti apa dari oleh-oleh tersebut?"].apply(simplify_impression)
df["Jenis Kelamin"] = df["Jenis Kelamin"].apply(lambda x: x.lower())

target2 = df[target].apply(simplify_category)
X = df.drop(columns=[target])
y = target2
print('Baris setelah preprocessing:', len(df))
print('Distribusi y:', y.value_counts().to_dict())

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
print('Train:', len(X_train), '| Test:', len(X_test))

def buat_pipeline(clf):
    pre = ColumnTransformer([('cat', OneHotEncoder(handle_unknown='ignore'), list(X.columns))])
    return Pipeline([('preprocessor', pre), ('classifier', clf)])

model_dict = {
    'Random Forest': RandomForestClassifier(n_estimators=300, criterion='gini',
                                            class_weight='balanced', random_state=42),
    'Decision Tree': DecisionTreeClassifier(random_state=42),
    'Naive Bayes': GaussianNB(),
    'K-Nearest Neighbor': KNeighborsClassifier(n_neighbors=5),
    'Support Vector Machine': SVC(random_state=42),
    'Logistic Regression': LogisticRegression(max_iter=5000, random_state=42),
}

baris = []
for nama, clf in model_dict.items():
    pipe = buat_pipeline(clf)
    pipe.fit(X_train, y_train)
    y_pred = pipe.predict(X_test)
    baris.append({
        'Model': nama,
        'Akurasi': accuracy_score(y_test, y_pred),
        'Presisi': precision_score(y_test, y_pred, average='weighted', zero_division=0),
        'Recall': recall_score(y_test, y_pred, average='weighted', zero_division=0),
        'F1-Score': f1_score(y_test, y_pred, average='weighted', zero_division=0),
    })

out = pd.DataFrame(baris).sort_values('Akurasi', ascending=False)
print()
print(out.to_string(index=False, float_format=lambda v: f'{v:.4f}'))
ak_rf = out.loc[out['Model'] == 'Random Forest', 'Akurasi'].iloc[0]
print()
print('[OK] RF mereproduksi 0.9024' if abs(ak_rf - 0.9024) <= 0.001
      else f'[PERINGATAN] RF = {ak_rf:.4f} != 0.9024')
out.to_csv('hasil_perbandingan_model.csv', index=False, float_format='%.4f')
print('Tersimpan: hasil_perbandingan_model.csv')
