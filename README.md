# Sistem Pemesanan Restoran dengan Integrasi Gemini AI

Sistem ini merupakan sistem agen untuk pemesanan makanan restoran dengan antarmuka web dan dukungan kecerdasan buatan melalui Google Gemini API. Sistem ini memproses pesanan dari pelanggan melalui pesan teks dan kemudian memprosesnya melalui berbagai agen otomatis dengan bantuan AI.

## Fitur

- Parsing pesanan dari teks
- Validasi item pesanan
- Cek ketersediaan stok
- Simulasi persiapan makanan
- Simulasi pengiriman
- Tampilan antarmuka web yang sederhana
- **Pemrosesan pesan cerdas menggunakan Google Gemini AI**
- **Saran menu personalisasi berdasarkan preferensi pelanggan**
- **Pengenalan item fleksibel menggunakan NLP**

## Cara Menjalankan

1. Pastikan Python terinstal di sistem Anda
2. Install dependensi: `pip install -r requirements.txt`
3. Dapatkan API key dari [Google AI Studio](https://aistudio.google.com/) dan simpan di file `.env`
4. Jalankan server: `python app.py`
5. Buka browser dan kunjungi: `http://localhost:5000`

## Setup Google Gemini API

1. Dapatkan API key dari [Google AI Studio](https://aistudio.google.com/)
2. Buat file `.env` di direktori utama proyek
3. Tambahkan API key Anda ke file `.env`:
   ```
   GEMINI_API_KEY=your_actual_api_key_here
   ```
4. Lihat dokumentasi lengkap di `GEMINI_INTEGRATION.md`

## Format Pesanan

Format pesanan yang diterima oleh sistem:

```
Nama: [nama pelanggan]
Alamat: [alamat pelanggan]
[item] [jumlah]
[item] [jumlah]
```

Atau bisa juga dalam format:

```
Nama - [nama pelanggan]
Alamat - [alamat pelanggan]
[item] [jumlah]
```

## Item yang Tersedia

- Ayam Geprek
- Nasi Goreng
- Mie Goreng
- Es Teh
- Es Jeruk
- Nasi Campur
- Milo Cold
- Nasi Kuning
- Nasi Uduk
- Jus Alpukat
- Jus Mangga
- Air Mineral
- Bakso
- Soto
- Gado Gado
- Rendang
- Sate
- Gudeg
- Coto Makassar
- Nasi Rames
- Bubur Ayam
- Pecel Lele
- Ayam Bakar
- Ayam Goreng
- Ikan Goreng
- Cumi Goreng
- Udang Goreng
- Tahu Telur
- Ketoprak
- Nasi Padang
- Gulai
- Opor Ayam
- Sambal Goreng
- Telur Dadar
- Tempe Goreng
- Tahu Goreng
- Kerupuk
- Lalapan
- Sambal
- Nasi Putih
- Mie Rebus
- Mie Goreng Panggang
- Mie Nyemek
- Bakmi
- Bihun Goreng
- Kwetiau Goreng
- Es Campur
- Es Doger
- Es Buah
- Jus Jambu
- Jus Jeruk
- Jus Wortel
- Air Es
- Air Hangat
- Susu
- Teh Hangat
- Kopi
- Kopi Susu
- Teh Tarik
- Cappuccino
- Milkshake
- Smoothies
- Sop Buah
- Puding
- Es Krim
- Jus Tomat
- Jus Markisa
- Jus Sirsak
- Jus Pepaya
- Jus Durian
- Jus Nangka
- Jus Manggis
- Air Kelapa
- Jamu
- Wedang Jahe
- Sari Kurma
- Lemon Tea
- Lychee Tea
- Peach Tea
- Green Tea
- Milk Tea
- Boba Milk Tea
- Chocolate
- Oreo Shake
- Strawberry Shake
- Vanilla Shake
- Caramel Latte
- Mocha
- Americano
- Latte
- Macchiato
- Espresso

## Contoh-contoh Pesanan

### Contoh 1: Pesanan Lengkap
```
Nama: Sari
Alamat: Jl Merpati No 5
Ayam Geprek 2
Es Teh 2
```

### Contoh 2: Pesanan dengan Pemisahan Titik Dua
```
Nama: Budi Santoso
Alamat: Perumahan Mawar Indah Blok C7
Nasi Goreng 1
Mie Goreng 1
Es Jeruk 3
```

### Contoh 3: Pesanan Banyak Item
```
Nama: Imanuel
Alamat: Unklab no 09
Ayam Geprek 2
Nasi Goreng 2
Es Teh 4
Es Jeruk 2
```

### Contoh 4: Pesanan Dengan Spasi di Nama
```
Nama: Jhonny Deep
Alamat: Bandung
Mie Goreng 3
Es Teh 5
```

### Contoh 5: Pesanan Sederhana
```
Nama: Maya
Alamat: Surabaya
Nasi Goreng 1
```

### Contoh 6: Format Campuran
```
Nama: Dian Kusuma
Alamat: Jl Kenanga Putih 23
Ayam Geprek 3
Es Jeruk 2
```

### Contoh 7: Pesanan Kompleks dengan Banyak Item
```
Nama: Budi Santoso
Alamat: Jl. Gatot Subroto No. 10, Jakarta
Nasi Campur 2
Milo Cold 3
Nasi Uduk 1
Jus Alpukat 2
Sate 5
Es Krim 4
```

### Contoh 8: Pesanan dengan Berbagai Jenis Minuman
```
Nama: Rina Wijaya
Alamat: Bandung
Kopi 2
Teh Tarik 3
Milkshake 2
Air Mineral 5
```

### Contoh 9: Pesanan dengan Berbagai Jenis Makanan
```
Nama: Andi Pratama
Alamat: Surabaya
Rendang 1
Soto 2
Bakso 3
Gado Gado 1
```

### Contoh 10: Pesanan dengan Pemisahan Titik Dua
```
Nama: Sari Wulandari
Alamat: Perumahan Mawar Indah Blok A5
Nasi Padang 2
Jus Mangga 4
Sate 6
```

## Catatan

- Sistem ini menyimpan riwayat pesanan ke database `els_kitchen.db`
- Stok makanan disimpan di database dan diperbarui secara real-time
- Sistem akan memproses pesanan hanya jika semua item tersedia dalam stok
- Jika salah satu item tidak dikenal atau tidak tersedia, pesanan akan ditandai perlu persetujuan
- Dengan integrasi Gemini AI, sistem dapat memahami pesan pelanggan dengan lebih baik termasuk ekstraksi informasi kontekstual dan saran menu personalisasi

## Penjelasan Agan

- **Customer Agent**: Menerima pesanan dari pelanggan
- **Order Agent**: Memproses dan mem-parse pesanan
- **Inventory Agent**: Mengecek ketersediaan stok di database
- **Kitchen Agent**: Mensimulasikan persiapan makanan
- **Delivery Agent**: Mensimulasikan proses pengantaran
- **Approval Agent**: Spesialis Penanganan Anomali/Manual. Tugas Utama: Menangani pesanan yang memerlukan persetujuan manual (misalnya, item pesanan tidak teridentifikasi)
- **Gemini Agent**: Agan cerdas berbasis AI Google Gemini. Tugas Utama: Membantu memproses pesan pelanggan dengan pemahaman kontekstual dan memberikan saran menu personalisasi