# n8n

Middleware yang menghubungkan Frontend (React), Model ML (Flask/Random Forest), dan Gemini API.

## Workflow

File workflow ada di `workflows/recommendation-workflow.json`.

### Alur Workflow

```
Webhook → Call RF Model (Flask) → Build Prompt → Call Gemini API → Format Response → Respond to Webhook
```

1. **Webhook** — Menerima POST request dari Frontend berisi 8 field form (7 fitur model + kota_tujuan)
2. **Call RF Model** — POST ke Flask API `/predict` dengan 7 fitur model → mendapat kategori
3. **Build Prompt** — Membuat prompt Gemini menggunakan kategori + data asli dari Webhook
4. **Call Gemini API** — POST ke Gemini API dengan prompt → mendapat 5 rekomendasi produk
5. **Format Response** — Parse response Gemini → extract array produk
6. **Respond to Webhook** — Kirim `{ kategori, produk[] }` ke Frontend

### Cara Import Workflow

1. Jalankan n8n: `docker-compose up -d n8n`
2. Buka n8n UI di browser: `http://localhost:5678`
3. Login (pertama kali, buat akun admin)
4. Klik menu **...** (pojok kanan atas) → **Import from File**
5. Upload file `workflows/recommendation-workflow.json`
6. Pastikan semua node ter-import dengan benar

### Konfigurasi yang Diperlukan

1. **Environment Variable** — Set `GEMINI_API_KEY` di docker-compose.yml:
   ```yaml
   environment:
     - GEMINI_API_KEY=your_gemini_api_key_here
   ```

2. **URL Flask** — Pastikan service Flask berjalan di `http://flask:5000` (internal Docker network). Sesuaikan di node "Call RF Model" jika beda.

### Endpoint Webhook

Setelah workflow di-import dan diaktifkan:
- **POST** `http://localhost:8005/webhook/recommend`

Request body:
```json
{
  "penerima": "Keluarga",
  "usia_penerima": 50,
  "kota_tujuan": "Yogyakarta",
  "status_user": "Karyawan",
  "durasi_perjalanan": 48,
  "kesan_diinginkan": "Sopan",
  "budget": "< Rp 20.000",
  "tren_oleh_oleh": "Legendaris (Tradisional/Autentik)"
}
```

Response:
```json
{
  "kategori": "Makanan Legendaris",
  "produk": [
    {
      "nama": "Bakpia Pathok",
      "harga": "Rp 15.000 - Rp 30.000",
      "deskripsi": "Kue isi kacang hijau legendaris",
      "highlight": "Cocok untuk keluarga, rasa original & coklat"
    }
  ]
}
```
