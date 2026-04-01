const pilihanPenerima = [
  { value: 'Keluarga', label: 'Keluarga', emoji: '👨‍👩‍👧‍👦' },
  { value: 'Rekan Kerja', label: 'Rekan Kerja', emoji: '👔' },
  { value: 'Pasangan', label: 'Pasangan', emoji: '❤️' },
  { value: 'Teman', label: 'Teman', emoji: '🤝' },
  { value: 'Diri Sendiri', label: 'Diri Sendiri', emoji: '🧑' },
  { value: 'Tetangga/Kenalan', label: 'Tetangga/Kenalan', emoji: '🏘️' },
]

const pilihanUsia = [
  { value: '< 10 tahun', label: '< 10 tahun' },
  { value: '10-17 tahun', label: '10-17 tahun' },
  { value: '18-24 tahun', label: '18-24 tahun' },
  { value: '25-35 tahun', label: '25-35 tahun' },
  { value: '36-50 tahun', label: '36-50 tahun' },
  { value: '> 50 tahun', label: '> 50 tahun' },
]

export default function StepPenerima({ data, onChange }) {
  return (
    <div className="space-y-8">
      <div>
        <h3 className="text-lg font-semibold text-gray-800 mb-1">
          Kepada siapa oleh-oleh ini akan diberikan?
        </h3>
        <p className="text-sm text-gray-500 mb-4">Pilih penerima oleh-oleh</p>
        <div className="grid grid-cols-2 md:grid-cols-3 gap-3">
          {pilihanPenerima.map((opt) => (
            <button
              key={opt.value}
              type="button"
              onClick={() => onChange('penerima', opt.value)}
              className={`p-4 rounded-xl border-2 text-center transition-all cursor-pointer
                ${data.penerima === opt.value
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
          Berapa usia penerima oleh-oleh?
        </h3>
        <p className="text-sm text-gray-500 mb-4">Perkiraan usia penerima</p>
        <div className="grid grid-cols-2 md:grid-cols-3 gap-3">
          {pilihanUsia.map((opt) => (
            <button
              key={opt.value}
              type="button"
              onClick={() => onChange('usia_penerima', opt.value)}
              className={`p-3 rounded-xl border-2 text-center transition-all cursor-pointer text-sm font-medium
                ${data.usia_penerima === opt.value
                  ? 'border-amber-500 bg-amber-50 text-amber-700 shadow-md'
                  : 'border-gray-200 bg-white text-gray-600 hover:border-amber-300 hover:bg-amber-50/50'
                }`}
            >
              {opt.label}
            </button>
          ))}
        </div>
      </div>
    </div>
  )
}
