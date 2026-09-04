const pilihanJenisKelamin = [
  { value: 'pria', label: 'Pria', emoji: '👨' },
  { value: 'wanita', label: 'Wanita', emoji: '👩' },
]

const pilihanUsia = [
  { value: 'Dewasa Muda', label: 'Dewasa Muda', emoji: '🧑', desc: '18–30 tahun' },
  { value: 'Dewasa', label: 'Dewasa', emoji: '🧔', desc: '31–50 tahun' },
  { value: 'Dewasa Senior', label: 'Dewasa Senior', emoji: '🧓', desc: '51+ tahun' },
]

const pilihanPenerima = [
  { value: 'Keluarga', label: 'Keluarga', emoji: '👨‍👩‍👧‍👦' },
  { value: 'Pasangan', label: 'Pasangan', emoji: '❤️' },
  { value: 'Sosial', label: 'Sosial', emoji: '🤝' },
]

export default function StepPenerima({ data, errors, onChange }) {
  return (
    <div className="space-y-8">
      <div>
        <h3 className="text-lg font-semibold text-gray-800 mb-1">
          Jenis kelamin penerima?
        </h3>
        <p className="text-sm text-gray-500 mb-4">Pilih jenis kelamin penerima oleh-oleh</p>
        <div className="grid grid-cols-2 gap-3">
          {pilihanJenisKelamin.map((opt) => (
            <button
              key={opt.value}
              type="button"
              onClick={() => onChange('jenis_kelamin', opt.value)}
              className={`p-4 rounded-xl border-2 text-center transition-all cursor-pointer
                ${data.jenis_kelamin === opt.value
                  ? 'border-amber-500 bg-amber-50 text-amber-700 shadow-md'
                  : 'border-gray-200 bg-white text-gray-600 hover:border-amber-300 hover:bg-amber-50/50'
                }`}
            >
              <div className="text-2xl mb-1">{opt.emoji}</div>
              <div className="text-sm font-medium">{opt.label}</div>
            </button>
          ))}
        </div>
        {errors.jenis_kelamin && <p className="mt-2 text-sm text-red-600">{errors.jenis_kelamin}</p>}
      </div>

      <div>
        <h3 className="text-lg font-semibold text-gray-800 mb-1">
          Rentang usia penerima?
        </h3>
        <p className="text-sm text-gray-500 mb-4">Pilih rentang usia penerima oleh-oleh</p>
        <div className="grid grid-cols-3 gap-3">
          {pilihanUsia.map((opt) => (
            <button
              key={opt.value}
              type="button"
              onClick={() => onChange('usia', opt.value)}
              className={`p-4 rounded-xl border-2 text-center transition-all cursor-pointer
                ${data.usia === opt.value
                  ? 'border-amber-500 bg-amber-50 text-amber-700 shadow-md'
                  : 'border-gray-200 bg-white text-gray-600 hover:border-amber-300 hover:bg-amber-50/50'
                }`}
            >
              <div className="text-2xl mb-1">{opt.emoji}</div>
              <div className="text-sm font-medium">{opt.label}</div>
              <div className="text-xs text-gray-400">{opt.desc}</div>
            </button>
          ))}
        </div>
        {errors.usia && <p className="mt-2 text-sm text-red-600">{errors.usia}</p>}
      </div>

      <div>
        <h3 className="text-lg font-semibold text-gray-800 mb-1">
          Kepada siapa oleh-oleh ini akan diberikan?
        </h3>
        <p className="text-sm text-gray-500 mb-4">Pilih penerima oleh-oleh</p>
        <div className="grid grid-cols-3 gap-3">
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
        {errors.penerima && <p className="mt-2 text-sm text-red-600">{errors.penerima}</p>}
      </div>
    </div>
  )
}
