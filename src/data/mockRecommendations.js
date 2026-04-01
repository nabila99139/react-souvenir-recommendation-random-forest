// Mock prediction function - mensimulasikan output dari Random Forest model.
// Nanti akan diganti dengan API call ke backend Flask/FastAPI.

const categoryData = {
  'Makanan Legendaris': {
    emoji: '🍰',
    description: 'Oleh-oleh makanan klasik yang sudah terkenal dan menjadi ikon daerah. Cocok untuk semua kalangan dan tahan lama.',
    examples: [
      { nama: 'Bakpia Pathok (Yogyakarta)', harga: 'Rp 15.000 - Rp 30.000', highlight: 'Isi 10-20 biji, rasa original & coklat' },
      { nama: 'Keripik Singkong (Bandung)', harga: 'Rp 20.000 - Rp 35.000', highlight: 'Renyah dan tahan lama, aneka rasa' },
      { nama: 'Pia Kaling (Kupang)', harga: 'Rp 25.000 - Rp 40.000', highlight: 'Kue khas NTT dengan isian yang legit' },
    ],
  },
  'Makanan Ringan Sharing': {
    emoji: '🍿',
    description: 'Camilan yang cocok dibagi-bagi ke banyak orang. Praktis dan mengenyangkan, ideal untuk rekan kerja atau teman.',
    examples: [
      { nama: 'Keripik Tempe (Malang)', harga: 'Rp 15.000 - Rp 25.000', highlight: 'Renyah, aneka rasa, hemat untuk sharing' },
      { nama: 'Peyek Kacang (Jawa Tengah)', harga: 'Rp 10.000 - Rp 20.000', highlight: 'Gurih dan renyah, tahan lama' },
      { nama: 'Sagon Kelapa (Betawi)', harga: 'Rp 15.000 - Rp 25.000', highlight: 'Manis dan wangi kelapa, packaging cantik' },
    ],
  },
  'Fashion/Aksesoris': {
    emoji: '💍',
    description: 'Aksesoris atau fashion item khas daerah yang estetik dan fungsional. Bisa dipakai sehari-hari.',
    examples: [
      { nama: 'Gelang Sulam (Lombok)', harga: 'Rp 25.000 - Rp 75.000', highlight: 'Handmade, motif tradisional Sasak' },
      { nama: 'Batik Cap (Solo/Pekalongan)', harga: 'Rp 50.000 - Rp 150.000', highlight: 'Kain batik asli, motif klasik' },
      { nama: 'Kalung Manik (Kalimantan)', harga: 'Rp 30.000 - Rp 80.000', highlight: 'Beaded necklace khas Dayak' },
    ],
  },
  'Camilan Viral': {
    emoji: '🔥',
    description: 'Makanan kekinian yang sedang trending di sosial media. Cocok untuk yang suka mengikuti tren dan ingin kesan "update".',
    examples: [
      { nama: 'Basreng (Bandung)', harga: 'Rp 15.000 - Rp 30.000', highlight: 'Basreng goreng renyah, level pedas可选' },
      { nama: 'Maksuba (Banjarmasin)', harga: 'Rp 25.000 - Rp 50.000', highlight: 'Kue lapis legit viral dari Kalimantan' },
      { nama: 'Coklat Sebatang (Magelang)', harga: 'Rp 20.000 - Rp 40.000', highlight: 'Coklat premium dengan topping unik' },
    ],
  },
  'Makanan Awet/Kering': {
    emoji: '🥜',
    description: 'Makanan kering yang awet lama dan mudah dibawa. Ideal untuk perjalanan jauh atau stok di rumah.',
    examples: [
      { nama: 'Dendeng Batokok (Padang)', harga: 'Rp 40.000 - Rp 80.000', highlight: 'Daging sapi iris tipis, bumbu rempah' },
      { nama: 'Kerupuk Bawang (Semarang)', harga: 'Rp 15.000 - Rp 25.000', highlight: 'Kerupuk tebal rasa bawang, tahan lama' },
      { nama: 'Abon Ikan (Ternate)', harga: 'Rp 30.000 - Rp 50.000', highlight: 'Abon dari ikan tuna segar' },
    ],
  },
  'Souvenir Premium': {
    emoji: '✨',
    description: 'Oleh-oleh premium untuk kesan mewah dan formal. Cocok untuk atasan, client, atau acara penting.',
    examples: [
      { nama: 'Kopi Arabika Gayo (Aceh)', harga: 'Rp 75.000 - Rp 150.000', highlight: 'Specialty coffee, single origin' },
      { nama: 'Madu Hutan Kalimantan', harga: 'Rp 80.000 - Rp 200.000', highlight: 'Madu murni dari hutan tropis' },
      { nama: 'Songket Palembang (kecil)', harga: 'Rp 100.000 - Rp 300.000', highlight: 'Kain tenun emas tradisional' },
    ],
  },
  'Pajangan Estetik': {
    emoji: '🎨',
    description: 'Barang hias atau dekorasi rumah yang estetik dan bernuansa lokal. Cocok untuk orang yang suka mempercantik ruangan.',
    examples: [
      { nama: 'Ukiran Kayu Jepara', harga: 'Rp 50.000 - Rp 200.000', highlight: 'Hand-carved, motif tradisional Jawa' },
      { nama: 'Lukisan Kaca Cirebon', harga: 'Rp 30.000 - Rp 100.000', highlight: 'Glass painting khas Cirebon' },
      { nama: 'Pottery Lombok', harga: 'Rp 25.000 - Rp 75.000', highlight: 'Gerabah handmade, desain minimalis' },
    ],
  },
  'Perawatan Tubuh': {
    emoji: '🧴',
    description: 'Produk perawatan tubuh berbahan alami khas daerah. Cocok untuk yang suka self-care dan produk natural.',
    examples: [
      { nama: 'Sabun Susu Etawa (Kaligesing)', harga: 'Rp 20.000 - Rp 40.000', highlight: 'Sabun natural untuk kulit halus' },
      { nama: 'Lulur Tradisional (Solo)', harga: 'Rp 15.000 - Rp 35.000', highlight: 'Rempah-rempah asli keraton' },
      { nama: 'Minyak Kemiri (Bogor)', harga: 'Rp 25.000 - Rp 50.000', highlight: 'Untuk perawatan rambut tradisional' },
    ],
  },
  'Bumbu/Sambal': {
    emoji: '🌶️',
    description: 'Bumbu dapur atau sambal khas daerah yang bisa dipakai sehari-hari. Cocok untuk pecinta masakan dan kemewahan rasa.',
    examples: [
      { nama: 'Sambal Matah (Bali)', harga: 'Rp 15.000 - Rp 30.000', highlight: 'Sambal bawang segar khas Bali' },
      { nama: 'Bumbu Rawon (Surabaya)', harga: 'Rp 10.000 - Rp 25.000', highlight: 'Bumbu siap pakai untuk rawon autentik' },
      { nama: 'Rendang Kering (Padang)', harga: 'Rp 30.000 - Rp 60.000', highlight: 'Rendang awet, siap makan kapan saja' },
    ],
  },
  'Minuman Seduh': {
    emoji: '☕',
    description: 'Kopi, teh, atau minuman seduh khas daerah. Cocok untuk pencinta minuman dan ritual ngopi/teh.',
    examples: [
      { nama: 'Kopi Luwak (Lampung)', harga: 'Rp 50.000 - Rp 150.000', highlight: 'Kopi eksklusif, rasa halus dan unik' },
      { nama: 'Teh Walini (Bengkulu)', harga: 'Rp 20.000 - Rp 45.000', highlight: 'Teh hitam premium dari perkebunan' },
      { nama: 'Wedang Jahe (Kudus)', harga: 'Rp 15.000 - Rp 30.000', highlight: 'Jahe asli, hangat dan menyegarkan' },
    ],
  },
}

// Konversi usia range ke angka tengah (untuk logika prediksi)
const usiaMapping = {
  '< 10 tahun': 5,
  '10-17 tahun': 14,
  '18-24 tahun': 21,
  '25-35 tahun': 30,
  '36-50 tahun': 43,
  '> 50 tahun': 60,
}

// Konversi durasi range ke jam
const durasiMapping = {
  '< 6 jam': 3,
  '6-12 jam': 9,
  '13-24 jam': 18,
  '1-2 hari': 36,
  '3-5 hari': 96,
  '> 5 hari': 144,
}

export function predictRecommendation(input) {
  const { penerima, usia_penerima, durasi_perjalanan, status_user, kesan_diinginkan, budget, tren_oleh_oleh } = input

  const usia = usiaMapping[usia_penerima] || 30
  const durasi = durasiMapping[durasi_perjalanan] || 24

  // Logika prediksi sederhana - mensimulasikan Random Forest
  let kategori

  if (tren_oleh_oleh === 'Legendaris (Tradisional/Autentik)') {
    if (penerima === 'Keluarga' && usia > 40) {
      kategori = 'Makanan Legendaris'
    } else if (penerima === 'Rekan Kerja' && kesan_diinginkan === 'Formal') {
      kategori = 'Souvenir Premium'
    } else if (penerima === 'Pasangan' && (kesan_diinginkan === 'Akrab' || kesan_diinginkan === 'Kasih Sayang')) {
      kategori = 'Fashion/Aksesoris'
    } else if (penerima === 'Teman' && budget === '< Rp 20.000') {
      kategori = 'Makanan Ringan Sharing'
    } else if (kesan_diinginkan === 'Berbagi') {
      kategori = 'Makanan Awet/Kering'
    } else if (kesan_diinginkan === 'Unik') {
      kategori = 'Pajangan Estetik'
    } else if (penerima === 'Diri Sendiri') {
      kategori = 'Perawatan Tubuh'
    } else {
      kategori = 'Bumbu/Sambal'
    }
  } else {
    // Viral
    if (penerima === 'Teman' || penerima === 'Diri Sendiri') {
      kategori = 'Camilan Viral'
    } else if (penerima === 'Rekan Kerja') {
      kategori = 'Makanan Ringan Sharing'
    } else if (penerima === 'Keluarga' && budget === '< Rp 20.000') {
      kategori = 'Camilan Viral'
    } else if (penerima === 'Pasangan') {
      kategori = 'Fashion/Aksesoris'
    } else if (kesan_diinginkan === 'Formal') {
      kategori = 'Minuman Seduh'
    } else if (kesan_diinginkan === 'Kasih Sayang') {
      kategori = 'Perawatan Tubuh'
    } else {
      kategori = 'Camilan Viral'
    }
  }

  return {
    kategori,
    detail: categoryData[kategori],
  }
}

export { categoryData }
