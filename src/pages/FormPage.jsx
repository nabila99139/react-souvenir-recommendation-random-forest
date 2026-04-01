import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import StepPenerima from '../components/StepPenerima'
import StepPerjalanan from '../components/StepPerjalanan'
import StepPreferensi from '../components/StepPreferensi'

const steps = [
  { title: 'Penerima', component: StepPenerima },
  { title: 'Perjalanan', component: StepPerjalanan },
  { title: 'Preferensi', component: StepPreferensi },
]

const initialFormData = {
  penerima: '',
  usia_penerima: '',
  durasi_perjalanan: '',
  status_user: '',
  kota_tujuan: '',
  kesan_diinginkan: '',
  budget: '',
  tren_oleh_oleh: '',
}

const requiredFieldsPerStep = [
  ['penerima', 'usia_penerima'],
  ['status_user', 'kota_tujuan', 'durasi_perjalanan'],
  ['kesan_diinginkan', 'budget', 'tren_oleh_oleh'],
]

export default function FormPage() {
  const [currentStep, setCurrentStep] = useState(0)
  const [formData, setFormData] = useState(initialFormData)
  const navigate = useNavigate()

  const handleChange = (field, value) => {
    setFormData((prev) => ({ ...prev, [field]: value }))
  }

  const isStepValid = requiredFieldsPerStep[currentStep].every(
    (field) => formData[field] !== ''
  )

  const handleNext = () => {
    if (currentStep < steps.length - 1) {
      setCurrentStep((prev) => prev + 1)
    } else {
      // Submit - simpan ke sessionStorage dan pindah ke hasil
      sessionStorage.setItem('formData', JSON.stringify(formData))
      navigate('/hasil')
    }
  }

  const handleBack = () => {
    if (currentStep > 0) {
      setCurrentStep((prev) => prev - 1)
    }
  }

  const StepComponent = steps[currentStep].component

  return (
    <main className="max-w-2xl mx-auto px-4 py-8">
      {/* Progress Bar */}
      <div className="mb-8">
        <div className="flex items-center justify-between mb-2">
          {steps.map((step, i) => (
            <div key={i} className="flex items-center flex-1">
              <div className={`flex items-center justify-center w-8 h-8 rounded-full text-sm font-semibold transition-colors
                ${i <= currentStep ? 'bg-amber-500 text-white' : 'bg-gray-200 text-gray-400'}`}
              >
                {i + 1}
              </div>
              {i < steps.length - 1 && (
                <div className={`flex-1 h-1 mx-2 rounded transition-colors
                  ${i < currentStep ? 'bg-amber-500' : 'bg-gray-200'}`}
                />
              )}
            </div>
          ))}
        </div>
        <div className="flex justify-between text-xs text-gray-400">
          {steps.map((step, i) => (
            <span key={i} className={i === currentStep ? 'text-amber-600 font-medium' : ''}>
              {step.title}
            </span>
          ))}
        </div>
      </div>

      {/* Form Card */}
      <div className="bg-white rounded-2xl p-6 md:p-8 shadow-sm border border-gray-100">
        <div className="mb-2">
          <span className="text-sm text-amber-600 font-medium">
            Step {currentStep + 1} dari {steps.length}
          </span>
        </div>

        <StepComponent data={formData} onChange={handleChange} />

        {/* Navigation */}
        <div className="flex justify-between mt-8 pt-6 border-t border-gray-100">
          <button
            type="button"
            onClick={handleBack}
            disabled={currentStep === 0}
            className={`px-6 py-3 rounded-xl font-medium transition-colors cursor-pointer
              ${currentStep === 0
                ? 'text-gray-300 cursor-not-allowed'
                : 'text-gray-600 hover:bg-gray-100'
              }`}
          >
            ← Kembali
          </button>

          <button
            type="button"
            onClick={handleNext}
            disabled={!isStepValid}
            className={`px-8 py-3 rounded-xl font-semibold transition-colors cursor-pointer
              ${isStepValid
                ? 'bg-amber-600 hover:bg-amber-700 text-white shadow-lg shadow-amber-200'
                : 'bg-gray-200 text-gray-400 cursor-not-allowed'
              }`}
          >
            {currentStep === steps.length - 1 ? 'Lihat Rekomendasi 🎯' : 'Lanjut →'}
          </button>
        </div>
      </div>
    </main>
  )
}
