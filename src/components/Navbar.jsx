import { Link } from 'react-router-dom'

export default function Navbar() {
  return (
    <nav className="bg-white/80 backdrop-blur-md shadow-sm sticky top-0 z-50">
      <div className="max-w-5xl mx-auto px-4 py-3 flex items-center justify-between">
        <Link to="/" className="flex items-center gap-2 text-xl font-bold text-amber-700 no-underline">
          <span className="text-2xl">🎁</span>
          <span>SouvenirFinder</span>
        </Link>
        <div className="flex gap-4">
          <Link to="/" className="text-gray-600 hover:text-amber-700 font-medium no-underline transition-colors">
            Beranda
          </Link>
          <Link to="/rekomendasi" className="text-gray-600 hover:text-amber-700 font-medium no-underline transition-colors">
            Rekomendasi
          </Link>
        </div>
      </div>
    </nav>
  )
}
