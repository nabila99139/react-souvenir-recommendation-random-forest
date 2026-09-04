const pilihanKesan = [
  { value: 'Formal', label: 'Formal', emoji: '🎩' },
  { value: 'Personal', label: 'Personal', emoji: '😊' },
  { value: 'Santai', label: 'Santai', emoji: '🤲' },
]

const pilihanBudget = [
  { value: 'Murah', label: 'Murah', desc: 'Budget hemat' },
  { value: 'Sedang', label: 'Sedang', desc: 'Budget standar' },
  { value: 'Mahal', label: 'Mahal', desc: 'Premium' },
]

export default function StepPreferensi({ data, errors, onChange }) {
  return (
    <div className="space-y-8">
      <div>
        <h3 className="text-lg font-semibold text-gray-800 mb-1">
          Kesan utama yang ingin disampaikan?
        </h3>
        <p className="text-sm text-gray-500 mb-4">Pilih kesan yang paling sesuai</p>
        <div className="grid grid-cols-3 gap-3">
          {pilihanKesan.map((opt) => (
            <button
              key={opt.value}
              type="button"
              onClick={() => onChange('kesan', opt.value)}
              className={`p-4 rounded-xl border-2 text-center transition-all cursor-pointer
                ${data.kesan === opt.value
                  ? 'border-amber-500 bg-amber-50 text-amber-700 shadow-md'
                  : 'border-gray-200 bg-white text-gray-600 hover:border-amber-300 hover:bg-amber-50/50'
                }`}
            >
              <div className="text-2xl mb-1">{opt.emoji}</div>
              <div className="text-sm font-medium">{opt.label}</div>
            </button>
          ))}
        </div>
        {errors.kesan && <p className="mt-2 text-sm text-red-600">{errors.kesan}</p>}
      </div>

      <div>
        <h3 className="text-lg font-semibold text-gray-800 mb-1">
          Budget untuk satu item oleh-oleh?
        </h3>
        <p className="text-sm text-gray-500 mb-4">Perkiraan budget per item</p>
        <div className="grid grid-cols-3 gap-3">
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
        {errors.budget && <p className="mt-2 text-sm text-red-600">{errors.budget}</p>}
      </div>
    </div>
  )
}
