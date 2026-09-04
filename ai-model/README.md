# AI Model

Folder ini menampung artefak dan kode yang berkaitan dengan Random Forest. API Flask sementara berada di `src/`; artefak model tersimpan di `models/`; dan skrip pelatihan historis berada di `training/`.

## Menjalankan API

1. Buat dan aktifkan virtual environment Python.
2. Jalankan `pip install -r requirements.txt`.
3. Dari folder `ai-model`, jalankan `python -m src.app`.

Endpoint: `POST /recommend`. Body request harus berupa JSON dengan tujuh fitur model. Endpoint melakukan preprocessing memakai encoder dari artefak model dan mengembalikan kategori hasil prediksi Random Forest.

Saat aplikasi Flask dimulai, file `models/model_rekomendasi_oleh_oleh.pkl` dimuat menggunakan `joblib`. Artefak tersebut memuat classifier Random Forest, encoder input, encoder target, dan urutan fitur.
