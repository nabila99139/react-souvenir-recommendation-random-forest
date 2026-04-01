import { useEffect, useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { predictRecommendation } from '../data/mockRecommendations'
import RecommendationCard from '../components/RecommendationCard'

export default function ResultPage() {
  const [result, setResult] = useState(null)
  const [formData, setFormData] = useState(null)
  const navigate = useNavigate()

  useEffect(() => {
    const saved = sessionStorage.getItem('formData')
    if (!saved) {
      navigate('/rekomendasi')
      return
    }

    const parsed = JSON.parse(saved)
    setFormData(parsed)
    const prediction = predictRecommendation(parsed)
    setResult(prediction)
  }, [navigate])

  if (!result) return null

  return (
    <main className="max-w-3xl mx-auto px-4 py-8">
      {/* Header */}
      <div className="text-center mb-8">
        <div className="text-5xl mb-3">{result.detail.emoji}</div>
        <h1 className="text-3xl font-bold text-gray-800 mb-2">
          {result.kategori}
        </h1>
        <p className="text-gray-500 max-w-md mx-auto">
          {result.detail.description}
        </p>
      </div>

      {/* Input Summary */}
      {formData && (
        <div className="bg-white rounded-2xl p-5 mb-6 shadow-sm border border-gray-100">
          <h3 className="text-sm font-semibold text-gray-400 uppercase tracking-wide mb-3">
            Ringkasan Preferensi Anda
          </h3>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
            {[
              { label: 'Penerima', value: formData.penerima },
              { label: 'Usia', value: formData.usia_penerima },
              { label: 'Status', value: formData.status_user },
              { label: 'Kota Tujuan', value: formData.kota_tujuan },
              { label: 'Durasi', value: formData.durasi_perjalanan },
              { label: 'Kesan', value: formData.kesan_diinginkan },
              { label: 'Budget', value: formData.budget },
              { label: 'Tren', value: formData.tren_oleh_oleh },
            ].map((item) => (
              <div key={item.label} className="bg-amber-50 rounded-lg px-3 py-2">
                <div className="text-xs text-amber-600 font-medium">{item.label}</div>
                <div className="text-sm text-gray-700 font-semibold truncate">{item.value}</div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Recommendation Examples */}
      <div className="mb-8">
        <h2 className="text-xl font-bold text-gray-800 mb-4">
          Contoh Rekomendasi
        </h2>
        <div className="space-y-3">
          {result.detail.examples.map((example, i) => (
            <RecommendationCard key={i} example={example} index={i} />
          ))}
        </div>
      </div>

      {/* Note about AI */}
      <div className="bg-amber-50 border border-amber-200 rounded-xl p-4 mb-8 text-center">
        <p className="text-sm text-amber-700">
          <strong>Catatan:</strong> Rekomendasi ini berdasarkan algoritma Random Forest.
          Saat ini menggunakan prediksi simulasi. Setelah backend terhubung,
          hasil akan lebih akurat berdasarkan model ML yang sudah dilatih.
        </p>
      </div>

      {/* Actions */}
      <div className="flex flex-col sm:flex-row gap-3 justify-center">
        <Link
          to="/rekomendasi"
          className="inline-block bg-amber-600 hover:bg-amber-700 text-white font-semibold px-8 py-3 rounded-xl transition-colors no-underline text-center"
        >
          Rekomendasi Baru
        </Link>
        <Link
          to="/"
          className="inline-block bg-white hover:bg-gray-50 text-gray-700 font-semibold px-8 py-3 rounded-xl border border-gray-200 transition-colors no-underline text-center"
        >
          Kembali ke Beranda
        </Link>
      </div>
    </main>
  )
}
