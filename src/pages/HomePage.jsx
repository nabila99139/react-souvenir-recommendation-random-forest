import { Link } from 'react-router-dom'

export default function HomePage() {
  return (
    <main className="max-w-5xl mx-auto px-4 py-12">
      {/* Hero */}
      <section className="text-center py-16 md:py-24">
        <div className="text-6xl mb-6">🎁</div>
        <h1 className="text-4xl md:text-5xl font-bold text-gray-800 mb-4 leading-tight">
          Temukan Oleh-oleh<br />
          <span className="text-amber-600">yang Tepat</span>
        </h1>
        <p className="text-lg text-gray-500 max-w-xl mx-auto mb-8">
          Bingung pilih oleh-oleh? Jawab beberapa pertanyaan singkat dan kami
          akan merekomendasikan kategori oleh-oleh yang paling cocok untuk situasi kamu.
        </p>
        <Link
          to="/rekomendasi"
          className="inline-block bg-amber-600 hover:bg-amber-700 text-white font-semibold px-8 py-4 rounded-xl text-lg transition-colors shadow-lg shadow-amber-200 no-underline"
        >
          Mulai Rekomendasi →
        </Link>
      </section>

      {/* How it works */}
      <section className="py-12">
        <h2 className="text-2xl font-bold text-gray-800 text-center mb-10">
          Cara Kerja
        </h2>
        <div className="grid md:grid-cols-3 gap-6">
          {[
            {
              emoji: '📝',
              title: 'Jawab Pertanyaan',
              desc: 'Isi form singkat tentang penerima, perjalanan, dan preferensi kamu.',
            },
            {
              emoji: '🤖',
              title: 'AI Menganalisis',
              desc: 'Algoritma Random Forest menganalisis data kamu untuk menemukan rekomendasi terbaik.',
            },
            {
              emoji: '🎯',
              title: 'Dapatkan Rekomendasi',
              desc: 'Lihat kategori oleh-oleh yang paling cocok beserta contoh produknya.',
            },
          ].map((step, i) => (
            <div key={i} className="bg-white rounded-2xl p-6 shadow-sm border border-gray-100 text-center">
              <div className="text-4xl mb-3">{step.emoji}</div>
              <h3 className="font-semibold text-gray-800 mb-2">{step.title}</h3>
              <p className="text-gray-500 text-sm">{step.desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* Categories preview */}
      <section className="py-12">
        <h2 className="text-2xl font-bold text-gray-800 text-center mb-10">
          Kategori Rekomendasi
        </h2>
        <div className="flex flex-wrap justify-center gap-3">
          {[
            'Makanan Legendaris', 'Makanan Ringan Sharing', 'Fashion/Aksesoris',
            'Camilan Viral', 'Makanan Awet/Kering', 'Souvenir Premium',
            'Pajangan Estetik', 'Perawatan Tubuh', 'Bumbu/Sambal', 'Minuman Seduh',
          ].map((cat) => (
            <span
              key={cat}
              className="bg-white px-4 py-2 rounded-full text-sm text-gray-600 border border-amber-200 shadow-sm"
            >
              {cat}
            </span>
          ))}
        </div>
      </section>
    </main>
  )
}
