# Konsep Arsitektur - SouvenirFinder

## Overview
Website rekomendasi oleh-oleh menggunakan algoritma Random Forest.
User mengisi form → model memprediksi kategori → tampilkan produk spesifik per kota.

---

## Arsitektur Keseluruhan

```
┌─────────────────────────────────────────────────────────┐
│                    DATA COLLECTION                       │
│              (Dijalankan sekali / batch)                 │
│                                                         │
│  n8n Workflow:                                          │
│  Daftar Kota → Gemini API → Data Oleh-oleh → JSON/DB   │
└────────────────────────┬────────────────────────────────┘
                         │ (data disimpan di sini)
                         ▼
┌─────────────────────────────────────────────────────────┐
│                    RUNTIME (saat user pakai app)         │
│                                                         │
│  React Form ──→ Flask/FastAPI ──→ Random Forest Model   │
│                       │                    │             │
│                       │            Prediksi Kategori     │
│                       │                    │             │
│                       │◄───────────────────┘             │
│                       │                                  │
│                       ├──→ Lookup data kota + kategori   │
│                       │    (dari JSON yang n8n buat)     │
│                       │                                  │
│                       ▼                                  │
│              Response: kategori + produk spesifik        │
│                   per kota yang dipilih                  │
└─────────────────────────────────────────────────────────┘
```

---

## 1. n8n + Gemini (Data Collection - Offline)

n8n sebagai tool otomasi untuk kumpulkan data. Dijalankan sekali/batch, bukan tiap user request.

### Tahap 1: Generate List Kota

```
[Trigger / Manual]
    │
    ▼
[HTTP Request → Gemini API]
    │  Prompt: "Sebutkan semua kota di Indonesia yang terkenal
    │   oleh-oleh khasnya"
    ▼
[Parse JSON response]
    │
    ▼
[Hasil: Array nama kota]
    ["Jakarta", "Bandung", "Yogyakarta", "Surabaya", "Bali", ...]
```

### Tahap 2: Generate Detail Produk Per Kota

```
[Loop: untuk setiap kota dari hasil Tahap 1]
    │
    ▼
[HTTP Request → Gemini API]
    │  Prompt: "Sebutkan 10-15 oleh-oleh khas {kota}
    │   dengan format JSON: nama, kategori, harga, deskripsi,
    │   kenapa populer.
    │   Kategori harus salah satu dari:
    │   Makanan Legendaris, Makanan Ringan Sharing, Fashion/Aksesoris,
    │   Camilan Viral, Makanan Awet/Kering, Souvenir Premium,
    │   Pajangan Estetik, Perawatan Tubuh, Bumbu/Sambal, Minuman Seduh"
    ▼
[Parse JSON response dari Gemini]
    │
    ▼
[Simpan ke file JSON / Google Sheets]
    │
    ▼
[Next city...]
```

### Format JSON Hasil Akhir

```json
{
  "Jakarta": [
    {
      "nama": "Kerak Telor",
      "kategori": "Makanan Legendaris",
      "harga": "Rp 15.000 - Rp 25.000",
      "deskripsi": "Makanan tradisional Betawi dari telur dan ketan",
      "highlight": "Dibuat langsung di depan pembeli, rasa gurih"
    },
    ...
  ],
  "Yogyakarta": [
    {
      "nama": "Bakpia Pathok",
      "kategori": "Makanan Legendaris",
      "harga": "Rp 15.000 - Rp 30.000",
      "deskripsi": "Kue isi kacang hijau legendaris",
      "highlight": "Isi 10-20 biji, rasa original & coklat"
    },
    ...
  ],
  "Bandung": [...],
  "Bali": [...]
}
```

---

## 2. Flask/FastAPI (Backend - Runtime)

Backend yang serve setiap request dari user.

### Endpoint

```
POST /api/recommend

Request body:
{
  "penerima": "Keluarga",
  "usia_penerima": "36-50 tahun",
  "status_user": "Karyawan",
  "kota_tujuan": "Yogyakarta",
  "durasi_perjalanan": "1-2 hari",
  "kesan_diinginkan": "Sopan",
  "budget": "Rp 20.000 - Rp 50.000",
  "tren_oleh_oleh": "Legendaris (Tradisional/Autentik)"
}

Response:
{
  "kategori": "Makanan Legendaris",
  "deskripsi_kategori": "...",
  "produk": [
    {
      "nama": "Bakpia Pathok",
      "harga": "Rp 15.000 - Rp 30.000",
      "deskripsi": "...",
      "highlight": "..."
    },
    ...
  ]
}
```

### Flow Backend

1. Load Random Forest model (.joblib)
2. Encode input user menggunakan LabelEncoder yang sudah disimpan
3. Predict kategori menggunakan model
4. Load JSON data produk (hasil n8n)
5. Filter produk berdasarkan: kota_tujuan + kategori hasil prediksi
6. Return response ke React

---

## 3. React (Frontend)

### Tech Stack
- Vite + React
- Tailwind CSS
- React Router

### Pages
- `/` - Landing page
- `/rekomendasi` - Multi-step form (3 steps)
- `/hasil` - Hasil rekomendasi

### Form Input (7 fitur model + kota)
1. Penerima oleh-oleh
2. Usia penerima
3. Status pekerjaan penerima
4. Kota tujuan
5. Durasi perjalanan
6. Kesan diinginkan
7. Budget
8. Tren (Viral / Legendaris)

### Data Flow React
```
User isi form
    │
    ▼
POST ke Flask API /api/recommend
    │
    ▼
Terima response: kategori + list produk
    │
    ▼
Tampilkan di ResultPage
```

---

## Alasan Arsitektur Ini

| Pertanyaan | Jawaban |
|---|---|
| Kenapa n8n bukan API langsung? | n8n cocok untuk otomasi batch, bukan serve request real-time. Data souvenir per kota relatif statis, cukup di-generate sekali |
| Kenapa perlu Flask? | Flask handle 2 hal: load model ML (Random Forest) + serve data produk per kota. n8n tidak efisien untuk ini |
| Gemini dipanggil kapan? | Hanya saat kumpulkan data awal via n8n, bukan setiap user request. Jadi hemat API cost |

---

## Next Steps (Urutan Kerja)

1. **Bikin n8n workflow** → Tahap 1 (list kota) + Tahap 2 (detail produk per kota) via Gemini → simpan ke JSON
2. **Bikin Flask backend** → load model Random Forest + load data JSON → expose API `/api/recommend`
3. **Update React** → ganti mock data → panggil Flask API
