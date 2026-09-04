export default function RecommendationCard({ example, index }) {
  return (
    <div className="bg-white rounded-xl p-5 border border-gray-100 shadow-sm hover:shadow-md transition-shadow">
      <div className="flex items-start gap-4">
        <div className="flex-shrink-0 w-8 h-8 bg-amber-100 rounded-full flex items-center justify-center text-amber-700 font-bold text-sm">
          {index + 1}
        </div>
        <div className="flex-1 min-w-0">
          <h4 className="font-semibold text-gray-800">{example.nama}</h4>
          <span className="text-sm text-amber-600 font-medium">{example.harga}</span>
          {example.deskripsi && (
            <p className="text-sm text-gray-500 mt-2">{example.deskripsi}</p>
          )}
          {example.highlight && (
            <p className="text-sm text-gray-600 mt-1">{example.highlight}</p>
          )}
        </div>
      </div>
    </div>
  )
}
