// Mock prediction function - mensimulasikan output dari Random Forest model.
// Nanti akan diganti dengan API call ke backend Flask/FastAPI.

const categoryData = {
  'Fashion': {
    emoji: '💍',
    description: 'Aksesoris atau fashion item khas daerah yang estetik dan fungsional. Bisa dipakai sehari-hari.',
    examples: [
      { nama: 'Gelang Sulam (Lombok)', harga: 'Rp 25.000 - Rp 75.000', highlight: 'Handmade, motif tradisional Sasak' },
      { nama: 'Batik Cap (Solo/Pekalongan)', harga: 'Rp 50.000 - Rp 150.000', highlight: 'Kain batik asli, motif klasik' },
      { nama: 'Kalung Manik (Kalimantan)', harga: 'Rp 30.000 - Rp 80.000', highlight: 'Beaded necklace khas Dayak' },
    ],
  },
  'Makanan Legendaris': {
    emoji: '🍰',
    description: 'Oleh-oleh makanan klasik yang sudah terkenal dan menjadi ikon daerah. Cocok untuk semua kalangan dan tahan lama.',
    examples: [
      { nama: 'Bakpia Pathok (Yogyakarta)', harga: 'Rp 15.000 - Rp 30.000', highlight: 'Isi 10-20 biji, rasa original & coklat' },
      { nama: 'Keripik Singkong (Bandung)', harga: 'Rp 20.000 - Rp 35.000', highlight: 'Renyah dan tahan lama, aneka rasa' },
      { nama: 'Pia Kaling (Kupang)', harga: 'Rp 25.000 - Rp 40.000', highlight: 'Kue khas NTT dengan isian yang legit' },
    ],
  },
  'Makanan Ringan': {
    emoji: '🍿',
    description: 'Camilan yang cocok dibagi-bagi ke banyak orang. Praktis dan mengenyangkan, ideal untuk rekan kerja atau teman.',
    examples: [
      { nama: 'Keripik Tempe (Malang)', harga: 'Rp 15.000 - Rp 25.000', highlight: 'Renyah, aneka rasa, hemat untuk sharing' },
      { nama: 'Peyek Kacang (Jawa Tengah)', harga: 'Rp 10.000 - Rp 20.000', highlight: 'Gurih dan renyah, tahan lama' },
      { nama: 'Sagon Kelapa (Betawi)', harga: 'Rp 15.000 - Rp 25.000', highlight: 'Manis dan wangi kelapa, packaging cantik' },
    ],
  },
  'Souvenir': {
    emoji: '🎨',
    description: 'Barang hias atau dekorasi rumah yang estetik dan bernuansa lokal. Cocok untuk orang yang suka mempercantik ruangan.',
    examples: [
      { nama: 'Ukiran Kayu Jepara', harga: 'Rp 50.000 - Rp 200.000', highlight: 'Hand-carved, motif tradisional Jawa' },
      { nama: 'Lukisan Kaca Cirebon', harga: 'Rp 30.000 - Rp 100.000', highlight: 'Glass painting khas Cirebon' },
      { nama: 'Pottery Lombok', harga: 'Rp 25.000 - Rp 75.000', highlight: 'Gerabah handmade, desain minimalis' },
    ],
  },
}

export function predictRecommendation(input) {
  const { jenis_kelamin, usia, penerima, aktivitas, budget, kesan } = input

  // Logika prediksi sederhana - mensimulasikan Random Forest dengan 4 kategori
  let kategori

  if (penerima === 'Keluarga' && kesan === 'Formal') {
    kategori = 'Makanan Legendaris'
  } else if (kesan === 'Formal' && budget === 'Mahal') {
    kategori = 'Fashion'
  } else if (penerima === 'Pasangan') {
    kategori = 'Fashion'
  } else if (penerima === 'Sosial' && budget === 'Murah') {
    kategori = 'Makanan Ringan'
  } else if (kesan === 'Santai') {
    kategori = 'Makanan Ringan'
  } else if (budget === 'Mahal') {
    kategori = 'Souvenir'
  } else {
    kategori = 'Makanan Legendaris'
  }

  return {
    kategori,
    detail: categoryData[kategori],
  }
}

export { categoryData }
