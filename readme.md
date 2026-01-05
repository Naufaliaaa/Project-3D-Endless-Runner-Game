# 🎮 3D Endless Runner Game

Game endless runner 3D sederhana yang dibuat dengan Python, Pygame, dan OpenGL. Hindari rintangan sebanyak mungkin dan raih skor tertinggi!

![Game Screenshot](https://img.shields.io/badge/Python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 📋 Deskripsi

3D Endless Runner adalah game arcade di mana pemain mengontrol kubus merah yang berlari di jalur dengan 3 lajur. Tujuannya adalah menghindari rintangan merah yang datang dengan kecepatan yang semakin meningkat. Semakin lama Anda bertahan, semakin tinggi skor Anda!

### ✨ Fitur

- 🎨 **Grafis 3D** - Tampilan 3D dengan perspektif kamera yang smooth
- 🏃 **Gameplay Dinamis** - Kecepatan game meningkat seiring waktu
- 🎯 **Sistem Skor** - Skor bertambah otomatis dan bonus untuk setiap rintangan yang berhasil dihindari
- 🌈 **Visual Menarik** - Ground dengan grid pattern dan garis pembatas jalur
- 🔄 **Restart Mudah** - Tekan R untuk restart game kapan saja
- 📱 **Kontrol Sederhana** - Hanya gunakan tombol panah kiri/kanan

## 🛠️ Teknologi yang Digunakan

- **Python 3.7+**
- **Pygame** - Untuk windowing dan event handling
- **PyOpenGL** - Untuk rendering grafis 3D
- **OpenGL** - Graphics API untuk menggambar objek 3D

## 📦 Instalasi

### Prasyarat

Pastikan Anda sudah menginstall Python 3.7 atau versi yang lebih baru.

### Langkah Instalasi

1. **Clone atau download repository ini**
   ```bash
   git clone <repository-url>
   cd 3d-endless-runner
   ```

2. **Install dependencies yang diperlukan**
   ```bash
   pip install pygame PyOpenGL PyOpenGL_accelerate
   ```

   Atau menggunakan file requirements.txt (jika tersedia):
   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan game**
   ```bash
   python main.py
   ```

## 🎮 Cara Bermain

### Kontrol

| Tombol | Aksi |
|--------|------|
| **← (Panah Kiri)** | Pindah ke jalur kiri |
| **→ (Panah Kanan)** | Pindah ke jalur kanan |
| **R** | Restart game (setelah game over) |
| **ESC/Close Window** | Keluar dari game |

### Aturan Main

1. Pemain dimulai di jalur tengah
2. Hindari rintangan merah yang datang mendekat
3. Gunakan panah kiri/kanan untuk berpindah jalur
4. Skor bertambah secara otomatis setiap frame
5. Dapatkan bonus +10 poin untuk setiap rintangan yang berhasil dihindari
6. Game berakhir jika pemain menabrak rintangan
7. Kecepatan game meningkat seiring waktu - tantang diri Anda!

## 📁 Struktur Project

```
3d-endless-runner/
│
├── main.py              # File utama untuk menjalankan game
├── game_engine.py       # Logika game dan mekanik gameplay
├── renderer.py          # Rendering grafis 3D dan UI
├── README.md           # Dokumentasi project (file ini)
└── requirements.txt    # Dependencies (opsional)
```

### Penjelasan File

- **main.py**: Entry point aplikasi, mengatur window, game loop, dan koordinasi antara game engine dan renderer
- **game_engine.py**: Berisi class `GameEngine` yang menangani logika game seperti pergerakan pemain, spawning rintangan, deteksi tabrakan, dan sistem skor
- **renderer.py**: Berisi class `Renderer` yang menangani semua aspek visual - menggambar objek 3D, ground, dan UI

## 🎯 Tips & Trik

- 💡 **Antisipasi**: Lihat rintangan yang datang dari jauh dan bersiap untuk berpindah jalur
- 🏃 **Stay Calm**: Semakin cepat game berjalan, semakin penting untuk tetap tenang
- 🎮 **Timing**: Pindah jalur di waktu yang tepat - jangan terlalu cepat atau terlalu lambat
- 🔄 **Practice**: Game ini tentang muscle memory - semakin sering bermain, semakin baik Anda!

## 🐛 Troubleshooting

### Game tidak berjalan atau error saat start

**Solusi:**
- Pastikan semua dependencies terinstall dengan benar
- Coba install ulang PyOpenGL: `pip install --upgrade PyOpenGL PyOpenGL_accelerate`
- Pastikan driver grafis Anda up-to-date

### FPS rendah atau lag

**Solusi:**
- Tutup aplikasi lain yang menggunakan banyak resource
- Update driver grafis Anda
- Jika masih lag, coba kurangi resolusi window di `main.py`

### Import error

**Solusi:**
- Pastikan semua 3 file Python berada di folder yang sama
- Jalankan dari terminal/command prompt di folder yang sama dengan file

## 🚀 Pengembangan Lebih Lanjut

Ide untuk meningkatkan game ini:

- [ ] Tambahkan power-ups (shield, slow motion, dll)
- [ ] Sistem high score yang tersimpan
- [ ] Multiple jenis rintangan
- [ ] Background music dan sound effects
- [ ] Leaderboard online
- [ ] Skin/tema yang bisa dipilih
- [ ] Mode difficulty (easy, medium, hard)
- [ ] Animasi yang lebih smooth

## 📝 License

Project ini menggunakan MIT License - bebas untuk digunakan, dimodifikasi, dan didistribusikan.

## 👨‍💻 Kontributor

Dibuat dengan ❤️ menggunakan Python dan OpenGL

## 🙏 Acknowledgments

- Pygame community untuk dokumentasi yang excellent
- PyOpenGL untuk Python bindings yang powerful
- Semua yang telah memberikan feedback dan saran

---

**Selamat Bermain! 🎉**

Jika Anda menikmati game ini, jangan lupa untuk memberikan ⭐ star pada repository ini!