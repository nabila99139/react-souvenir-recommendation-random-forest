import { useEffect, useRef, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import StepPenerima from '../components/form/StepPenerima'
import StepPerjalanan from '../components/form/StepPerjalanan'
import StepPreferensi from '../components/form/StepPreferensi'
import { requestRecommendation } from '../services/recommendationService'

const steps = [
  { title: 'Penerima', component: StepPenerima },
  { title: 'Perjalanan', component: StepPerjalanan },
  { title: 'Preferensi', component: StepPreferensi },
]

const initialFormData = {
  jenis_kelamin: '',
  usia: '',
  penerima: '',
  kota_tujuan: '',
  aktivitas: '',
  kesan: '',
  budget: '',
}

const requiredFieldsPerStep = [
  ['jenis_kelamin', 'usia', 'penerima'],
  ['kota_tujuan', 'aktivitas'],
  ['kesan', 'budget'],
]

const loadingStages = [
  'Menganalisis preferensi Anda...',
  'Mencari rekomendasi oleh-oleh...',
  'Menyiapkan hasil...',
]

function getErrorMessage(error) {
  if (!error.response) {
    return 'Tidak dapat terhubung ke server. Periksa koneksi internet Anda.'
  }
  if (error.response.status === 504 || error.code === 'ECONNABORTED') {
    return 'Permintaan terlalu lama. Silakan coba lagi.'
  }
  const data = error.response.data
  if (data?.error) {
    return data.error
  }
  if (data?.message) {
    return data.message
  }
  return 'Gagal mendapatkan rekomendasi. Silakan coba lagi.'
}

export default function FormPage() {
  const [currentStep, setCurrentStep] = useState(0)
  const [formData, setFormData] = useState(initialFormData)
  const [errors, setErrors] = useState({})
  const [isSubmitting, setIsSubmitting] = useState(false)
  const [loadingStage, setLoadingStage] = useState(0)
  const [submitError, setSubmitError] = useState('')
  const navigate = useNavigate()
  const stageTimerRef = useRef(null)

  useEffect(() => {
    return () => {
      if (stageTimerRef.current) clearInterval(stageTimerRef.current)
    }
  }, [])

  const handleChange = (field, value) => {
    setFormData((prev) => ({ ...prev, [field]: value }))
    setErrors((prev) => ({ ...prev, [field]: '' }))
    setSubmitError('')
  }

  const validateStep = () => {
    const nextErrors = {}

    requiredFieldsPerStep[currentStep].forEach((field) => {
      if (formData[field] === '') nextErrors[field] = 'Field ini wajib diisi.'
    })

    setErrors(nextErrors)
    return Object.keys(nextErrors).length === 0
  }

  const startLoadingStages = () => {
    setLoadingStage(0)
    let currentStage = 0
    stageTimerRef.current = setInterval(() => {
      currentStage += 1
      if (currentStage < loadingStages.length) {
        setLoadingStage(currentStage)
      } else {
        clearInterval(stageTimerRef.current)
      }
    }, 3000)
  }

  const stopLoadingStages = () => {
    if (stageTimerRef.current) {
      clearInterval(stageTimerRef.current)
      stageTimerRef.current = null
    }
  }

  const handleNext = async () => {
    if (!validateStep()) return

    if (currentStep < steps.length - 1) {
      setCurrentStep((prev) => prev + 1)
    } else {
      setIsSubmitting(true)
      setSubmitError('')
      startLoadingStages()

      try {
        const response = await requestRecommendation(formData)

        if (response.data.error) {
          setSubmitError(response.data.message || 'Sistem prediksi sedang bermasalah. Silakan coba lagi.')
          return
        }

        sessionStorage.setItem('formData', JSON.stringify(formData))
        sessionStorage.setItem('apiResponse', JSON.stringify(response.data))
        navigate('/result')
      } catch (error) {
        setSubmitError(getErrorMessage(error))
      } finally {
        stopLoadingStages()
        setIsSubmitting(false)
      }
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

        <StepComponent data={formData} errors={errors} onChange={handleChange} />

        {submitError && (
          <div className="mt-6 rounded-xl bg-red-50 border border-red-200 px-4 py-3">
            <p className="text-sm text-red-700">{submitError}</p>
          </div>
        )}

        {/* Navigation */}
        <div className="flex justify-between mt-8 pt-6 border-t border-gray-100">
          <button
            type="button"
            onClick={handleBack}
            disabled={currentStep === 0 || isSubmitting}
            className={`px-6 py-3 rounded-xl font-medium transition-colors cursor-pointer
              ${(currentStep === 0 || isSubmitting)
                ? 'text-gray-300 cursor-not-allowed'
                : 'text-gray-600 hover:bg-gray-100'
              }`}
          >
            ← Kembali
          </button>

          <button
            type="button"
            onClick={handleNext}
            disabled={isSubmitting}
            className="cursor-pointer rounded-xl bg-amber-600 px-8 py-3 font-semibold text-white shadow-lg shadow-amber-200 transition-colors hover:bg-amber-700 disabled:cursor-not-allowed disabled:bg-amber-300"
          >
            {currentStep === steps.length - 1
              ? (isSubmitting ? 'Memproses...' : 'Kirim Rekomendasi')
              : 'Lanjut →'}
          </button>
        </div>
      </div>

      {/* Loading Overlay */}
      {isSubmitting && (
        <div className="fixed inset-0 bg-black/40 flex items-center justify-center z-50">
          <div className="bg-white rounded-2xl p-8 mx-4 max-w-sm w-full shadow-xl text-center">
            <div className="flex justify-center mb-5">
              <div className="w-10 h-10 border-[3px] border-amber-200 border-t-amber-600 rounded-full animate-spin" />
            </div>
            <p className="text-gray-700 font-medium mb-2">
              {loadingStages[loadingStage]}
            </p>
            <div className="flex justify-center gap-1.5 mt-4">
              {loadingStages.map((_, i) => (
                <div
                  key={i}
                  className={`w-2 h-2 rounded-full transition-colors ${
                    i <= loadingStage ? 'bg-amber-500' : 'bg-gray-200'
                  }`}
                />
              ))}
            </div>
          </div>
        </div>
      )}
    </main>
  )
}
