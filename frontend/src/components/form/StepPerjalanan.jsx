const pilihanKota = [
  { value: 'Jakarta', label: 'Jakarta' },
  { value: 'Bandung', label: 'Bandung' },
  { value: 'Yogyakarta', label: 'Yogyakarta' },
  { value: 'Semarang', label: 'Semarang' },
  { value: 'Surabaya', label: 'Surabaya' },
  { value: 'Malang', label: 'Malang' },
  { value: 'Bali', label: 'Bali' },
  { value: 'Solo', label: 'Solo' },
  { value: 'Padang', label: 'Padang' },
  { value: 'Makassar', label: 'Makassar' },
  { value: 'Medan', label: 'Medan' },
  { value: 'Lombok', label: 'Lombok' },
]

const pilihanAktivitas = [
  { value: 'Belum Bekerja', label: 'Belum Bekerja', emoji: '🎓' },
  { value: 'Pekerja', label: 'Pekerja', emoji: '💼' },
  { value: 'Lainnya', label: 'Lainnya', emoji: '📋' },
]

export default function StepPerjalanan({ data, errors, onChange }) {
  return (
    <div className="space-y-8">
      <div>
        <h3 className="text-lg font-semibold text-gray-800 mb-1">
          Kota tujuan perjalanan Anda?
        </h3>
        <p className="text-sm text-gray-500 mb-4">Pilih kota tujuan untuk rekomendasi oleh-oleh yang lebih spesifik</p>
        <div className="grid grid-cols-3 md:grid-cols-4 gap-2">
          {pilihanKota.map((opt) => (
            <button
              key={opt.value}
              type="button"
              onClick={() => onChange('kota_tujuan', opt.value)}
              className={`p-3 rounded-xl border-2 text-center transition-all cursor-pointer
                ${data.kota_tujuan === opt.value
                  ? 'border-amber-500 bg-amber-50 text-amber-700 shadow-md'
                  : 'border-gray-200 bg-white text-gray-600 hover:border-amber-300 hover:bg-amber-50/50'
                }`}
            >
              <div className="text-sm font-medium">{opt.label}</div>
            </button>
          ))}
        </div>
        {errors.kota_tujuan && <p className="mt-2 text-sm text-red-600">{errors.kota_tujuan}</p>}
      </div>

      <div>
        <h3 className="text-lg font-semibold text-gray-800 mb-1">
          Aktivitas utama penerima?
        </h3>
        <p className="text-sm text-gray-500 mb-4">Pilih yang paling sesuai untuk penerima oleh-oleh</p>
        <div className="grid grid-cols-3 gap-3">
          {pilihanAktivitas.map((opt) => (
            <button
              key={opt.value}
              type="button"
              onClick={() => onChange('aktivitas', opt.value)}
              className={`p-4 rounded-xl border-2 text-center transition-all cursor-pointer
                ${data.aktivitas === opt.value
                  ? 'border-amber-500 bg-amber-50 text-amber-700 shadow-md'
                  : 'border-gray-200 bg-white text-gray-600 hover:border-amber-300 hover:bg-amber-50/50'
                }`}
            >
              <div className="text-2xl mb-1">{opt.emoji}</div>
              <div className="text-sm font-medium">{opt.label}</div>
            </button>
          ))}
        </div>
        {errors.aktivitas && <p className="mt-2 text-sm text-red-600">{errors.aktivitas}</p>}
      </div>
    </div>
  )
}
