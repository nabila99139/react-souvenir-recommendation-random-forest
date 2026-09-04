import { Link } from 'react-router-dom'

export default function HomePage() {
  return (
    <main className="flex min-h-[calc(100vh-68px)] items-center justify-center px-4 py-16">
      <section className="w-full max-w-2xl rounded-3xl border border-amber-100 bg-white px-6 py-14 text-center shadow-sm md:px-12">
        <p className="mb-4 text-sm font-semibold uppercase tracking-[0.2em] text-amber-600">
          Rekomendasi Oleh-Oleh
        </p>
        <h1 className="mb-5 text-4xl font-bold leading-tight text-gray-800 md:text-5xl">
          Temukan oleh-oleh yang tepat untuk setiap orang
        </h1>
        <p className="mx-auto mb-8 max-w-xl text-lg leading-relaxed text-gray-500">
          Isi preferensi penerima dan perjalanan Anda untuk mendapatkan rekomendasi kategori oleh-oleh yang sesuai.
        </p>
        <Link
          to="/recommend"
          className="inline-flex items-center justify-center rounded-xl bg-amber-600 px-7 py-3.5 font-semibold text-white no-underline shadow-lg shadow-amber-200 transition-colors hover:bg-amber-700"
        >
          Mulai Rekomendasi
        </Link>
      </section>
    </main>
  )
}
