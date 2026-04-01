const pilihanStatus = [
  { value: 'Karyawan', label: 'Karyawan', emoji: '💼' },
  { value: 'Mahasiswa', label: 'Mahasiswa', emoji: '🎓' },
  { value: 'Wirausaha', label: 'Wirausaha', emoji: '🏪' },
  { value: 'Ibu Rumah Tangga', label: 'Ibu Rumah Tangga', emoji: '👩‍👧' },
  { value: 'Lainnya', label: 'Lainnya', emoji: '📋' },
]

const pilihanKota = [
  'Jakarta', 'Bandung', 'Yogyakarta', 'Surabaya', 'Bali', 'Semarang',
  'Malang', 'Solo', 'Padang', 'Makassar', 'Medan', 'Palembang',
  'Lombok', 'Balikpapan', 'Manado', 'Pekalongan', 'Cirebon', 'Lainnya',
]

const pilihanDurasi = [
  { value: '< 6 jam', label: '< 6 jam', desc: 'Seperti jalan-jalan sehari' },
  { value: '6-12 jam', label: '6-12 jam', desc: 'Perjalanan antar kota dekat' },
  { value: '13-24 jam', label: '13-24 jam', desc: 'Perjalanan antar provinsi' },
  { value: '1-2 hari', label: '1-2 hari', desc: 'Liburan pendek' },
  { value: '3-5 hari', label: '3-5 hari', desc: 'Liburan menengah' },
  { value: '> 5 hari', label: '> 5 hari', desc: 'Liburan panjang / mudik' },
]

export default function StepPerjalanan({ data, onChange }) {
  return (
    <div className="space-y-8">
      <div>
        <h3 className="text-lg font-semibold text-gray-800 mb-1">
          Status pekerjaan/aktivitas utama penerima?
        </h3>
        <p className="text-sm text-gray-500 mb-4">Pilih yang paling sesuai untuk penerima oleh-oleh</p>
        <div className="grid grid-cols-2 md:grid-cols-3 gap-3">
          {pilihanStatus.map((opt) => (
            <button
              key={opt.value}
              type="button"
              onClick={() => onChange('status_user', opt.value)}
              className={`p-4 rounded-xl border-2 text-center transition-all cursor-pointer
                ${data.status_user === opt.value
                  ? 'border-amber-500 bg-amber-50 text-amber-700 shadow-md'
                  : 'border-gray-200 bg-white text-gray-600 hover:border-amber-300 hover:bg-amber-50/50'
                }`}
            >
              <div className="text-2xl mb-1">{opt.emoji}</div>
              <div className="text-sm font-medium">{opt.label}</div>
            </button>
          ))}
        </div>
      </div>

      <div>
        <h3 className="text-lg font-semibold text-gray-800 mb-1">
          Anda ingin mencari oleh-oleh dari kota mana?
        </h3>
        <p className="text-sm text-gray-500 mb-4">Pilih kota tujuan perjalanan</p>
        <div className="grid grid-cols-3 md:grid-cols-6 gap-2">
          {pilihanKota.map((kota) => (
            <button
              key={kota}
              type="button"
              onClick={() => onChange('kota_tujuan', kota)}
              className={`p-2 rounded-xl border-2 text-center transition-all cursor-pointer text-sm font-medium
                ${data.kota_tujuan === kota
                  ? 'border-amber-500 bg-amber-50 text-amber-700 shadow-md'
                  : 'border-gray-200 bg-white text-gray-600 hover:border-amber-300 hover:bg-amber-50/50'
                }`}
            >
              {kota}
            </button>
          ))}
        </div>
      </div>

      <div>
        <h3 className="text-lg font-semibold text-gray-800 mb-1">
          Berapa lama durasi perjalanan Anda?
        </h3>
        <p className="text-sm text-gray-500 mb-4">Total durasi pergi-pulang</p>
        <div className="grid grid-cols-2 md:grid-cols-3 gap-3">
          {pilihanDurasi.map((opt) => (
            <button
              key={opt.value}
              type="button"
              onClick={() => onChange('durasi_perjalanan', opt.value)}
              className={`p-3 rounded-xl border-2 text-center transition-all cursor-pointer
                ${data.durasi_perjalanan === opt.value
                  ? 'border-amber-500 bg-amber-50 text-amber-700 shadow-md'
                  : 'border-gray-200 bg-white text-gray-600 hover:border-amber-300 hover:bg-amber-50/50'
                }`}
            >
              <div className="text-sm font-semibold">{opt.label}</div>
              <div className="text-xs text-gray-400 mt-1">{opt.desc}</div>
            </button>
          ))}
        </div>
      </div>
    </div>
  )
}
