# Integrasi Google Gemini API

## Cara Mengaktifkan API Gemini

1. Dapatkan API key dari [Google AI Studio](https://aistudio.google.com/)
2. Buat file `.env` di direktori utama proyek (sudah disediakan sebagai contoh di `.env`)
3. Tambahkan API key Anda ke file `.env`:
   ```
   GEMINI_API_KEY=your_actual_api_key_here
   ```

## Instalasi Dependencies

Pastikan untuk menginstal dependencies yang diperlukan:

```bash
pip install -r requirements.txt
```

## Fungsi GeminiAgent

Saat ini, sistem memiliki `GeminiAgent` yang menyediakan fungsi-fungsi berikut:

1. `process_message(raw_text, order)`: Memproses pesan pelanggan menggunakan AI untuk ekstraksi informasi
2. `suggest_menu(order)`: Memberikan saran menu berdasarkan pesan pelanggan

## Contoh Penggunaan

Agar GeminiAgent memproses pesan pelanggan, uncomment baris berikut di bagian utama program:

```python
# Use Gemini agent to improve message processing
order = gemini_agent.process_message(raw_message, order)
```

## Troubleshooting

Jika API tidak berfungsi:
- Pastikan API key benar dan aktif
- Pastikan file `.env` berada di direktori yang benar
- Cek apakah semua dependencies telah terinstal