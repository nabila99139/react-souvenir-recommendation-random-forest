const pilihanKesan = [
  { value: 'Sopan', label: 'Sopan', emoji: '🙏' },
  { value: 'Formal', label: 'Formal', emoji: '🎩' },
  { value: 'Akrab', label: 'Akrab', emoji: '😊' },
  { value: 'Berbagi', label: 'Berbagi', emoji: '🤲' },
  { value: 'Kasih Sayang', label: 'Kasih Sayang', emoji: '💝' },
  { value: 'Unik', label: 'Unik', emoji: '🌟' },
]

const pilihanBudget = [
  { value: '< Rp 20.000', label: '< Rp 20.000', desc: 'Budget hemat' },
  { value: 'Rp 20.000 - Rp 50.000', label: 'Rp 20.000 - Rp 50.000', desc: 'Budget standar' },
  { value: 'Rp 50.000 - Rp 100.000', label: 'Rp 50.000 - Rp 100.000', desc: 'Budget menengah' },
  { value: '> Rp 100.000', label: '> Rp 100.000', desc: 'Premium' },
]

const pilihanTren = [
  { value: 'Viral (Kekinian)', label: 'Viral (Kekinian)', emoji: '🔥', desc: 'Sedang trending, kekinian' },
  { value: 'Legendaris (Tradisional/Autentik)', label: 'Legendaris', emoji: '🏛️', desc: 'Tradisional, autentik khas daerah' },
]

export default function StepPreferensi({ data, onChange }) {
  return (
    <div className="space-y-8">
      <div>
        <h3 className="text-lg font-semibold text-gray-800 mb-1">
          Kesan utama yang ingin disampaikan?
        </h3>
        <p className="text-sm text-gray-500 mb-4">Pilih kesan yang paling sesuai</p>
        <div className="grid grid-cols-2 md:grid-cols-3 gap-3">
          {pilihanKesan.map((opt) => (
            <button
              key={opt.value}
              type="button"
              onClick={() => onChange('kesan_diinginkan', opt.value)}
              className={`p-4 rounded-xl border-2 text-center transition-all cursor-pointer
                ${data.kesan_diinginkan === opt.value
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
          Budget untuk satu item oleh-oleh?
        </h3>
        <p className="text-sm text-gray-500 mb-4">Perkiraan budget per item</p>
        <div className="grid grid-cols-2 gap-3">
          {pilihanBudget.map((opt) => (
            <button
              key={opt.value}
              type="button"
              onClick={() => onChange('budget', opt.value)}
              className={`p-3 rounded-xl border-2 text-center transition-all cursor-pointer
                ${data.budget === opt.value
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

      <div>
        <h3 className="text-lg font-semibold text-gray-800 mb-1">
          Lebih suka yang Viral atau Legendaris?
        </h3>
        <p className="text-sm text-gray-500 mb-4">Pilih preferensi tren</p>
        <div className="grid grid-cols-2 gap-4">
          {pilihanTren.map((opt) => (
            <button
              key={opt.value}
              type="button"
              onClick={() => onChange('tren_oleh_oleh', opt.value)}
              className={`p-5 rounded-xl border-2 text-center transition-all cursor-pointer
                ${data.tren_oleh_oleh === opt.value
                  ? 'border-amber-500 bg-amber-50 text-amber-700 shadow-md'
                  : 'border-gray-200 bg-white text-gray-600 hover:border-amber-300 hover:bg-amber-50/50'
                }`}
            >
              <div className="text-3xl mb-2">{opt.emoji}</div>
              <div className="text-sm font-semibold">{opt.label}</div>
              <div className="text-xs text-gray-400 mt-1">{opt.desc}</div>
            </button>
          ))}
        </div>
      </div>
    </div>
  )
}
