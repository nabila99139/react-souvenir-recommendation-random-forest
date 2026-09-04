import { useEffect, useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { predictRecommendation, categoryData } from '../data/mockRecommendations'
import RecommendationCard from '../components/recommendation/RecommendationCard'

function clearRecommendationData() {
  sessionStorage.removeItem('formData')
  sessionStorage.removeItem('apiResponse')
}

export default function ResultPage() {
  const [result, setResult] = useState(null)
  const [formData, setFormData] = useState(null)
  const [isUsingFallback, setIsUsingFallback] = useState(false)
  const navigate = useNavigate()

  useEffect(() => {
    const saved = sessionStorage.getItem('formData')
    if (!saved) {
      navigate('/recommend')
      return
    }

    const parsed = JSON.parse(saved)
    setFormData(parsed)

    const savedResponse = sessionStorage.getItem('apiResponse')
    if (savedResponse) {
      try {
        const apiData = JSON.parse(savedResponse)
        setResult({
          kategori: apiData.kategori,
          produk: apiData.produk || [],
          fallback: apiData.fallback || false,
        })
        return
      } catch {
        // API response tidak valid, fallback ke mock
      }
    }

    // Fallback: gunakan mock prediction (sambil menunggu backend terhubung)
    const prediction = predictRecommendation(parsed)
    setResult(prediction)
    setIsUsingFallback(true)
  }, [navigate])

  if (!result) return null

  const categoryInfo = categoryData[result.kategori]
  const produkList = result.produk || result.detail?.examples || []
  const showFallbackNote = isUsingFallback || result.fallback

  return (
    <main className="max-w-3xl mx-auto px-4 py-8">
      {/* Header */}
      <div className="text-center mb-8">
        <div className="text-5xl mb-3">{categoryInfo?.emoji || '🎁'}</div>
        <h1 className="text-3xl font-bold text-gray-800 mb-2">
          {result.kategori}
        </h1>
        <p className="text-gray-500 max-w-md mx-auto">
          {categoryInfo?.description || 'Rekomendasi berdasarkan preferensi Anda.'}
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
              { label: 'Jenis Kelamin', value: formData.jenis_kelamin },
              { label: 'Usia', value: formData.usia },
              { label: 'Penerima', value: formData.penerima },
              { label: 'Kota Tujuan', value: formData.kota_tujuan },
              { label: 'Aktivitas', value: formData.aktivitas },
              { label: 'Kesan', value: formData.kesan },
              { label: 'Budget', value: formData.budget },
            ].filter((item) => item.value).map((item) => (
              <div key={item.label} className="bg-amber-50 rounded-lg px-3 py-2">
                <div className="text-xs text-amber-600 font-medium">{item.label}</div>
                <div className="text-sm text-gray-700 font-semibold truncate">{item.value}</div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Recommendations */}
      {produkList.length > 0 ? (
        <div className="mb-8">
          <h2 className="text-xl font-bold text-gray-800 mb-4">
            {isUsingFallback ? 'Contoh Rekomendasi' : 'Rekomendasi untuk Anda'}
          </h2>
          <div className="space-y-3">
            {produkList.map((example, i) => (
              <RecommendationCard key={i} example={example} index={i} />
            ))}
          </div>
        </div>
      ) : (
        <div className="bg-yellow-50 border border-yellow-200 rounded-xl p-4 mb-8 text-center">
          <p className="text-sm text-yellow-700">
            Rekomendasi produk sedang dalam penyiapan. Silakan coba lagi nanti.
          </p>
        </div>
      )}

      {/* Note about fallback */}
      {showFallbackNote && (
        <div className="bg-amber-50 border border-amber-200 rounded-xl p-4 mb-8 text-center">
          <p className="text-sm text-amber-700">
            {isUsingFallback
              ? <><strong>Catatan:</strong> Saat ini menggunakan prediksi simulasi. Setelah backend terhubung, hasil akan lebih akurat berdasarkan model ML yang sudah dilatih.</>
              : <><strong>Catatan:</strong> Rekomendasi produk sedang tidak tersedia. Kategori telah diprediksi oleh model Random Forest.</>}
          </p>
        </div>
      )}

      {/* Actions */}
      <div className="flex flex-col sm:flex-row gap-3 justify-center">
        <Link
          to="/recommend"
          onClick={clearRecommendationData}
          className="inline-block bg-amber-600 hover:bg-amber-700 text-white font-semibold px-8 py-3 rounded-xl transition-colors no-underline text-center"
        >
          Rekomendasi Baru
        </Link>
        <Link
          to="/"
          onClick={clearRecommendationData}
          className="inline-block bg-white hover:bg-gray-50 text-gray-700 font-semibold px-8 py-3 rounded-xl border border-gray-200 transition-colors no-underline text-center"
        >
          Kembali ke Beranda
        </Link>
      </div>
    </main>
  )
}
