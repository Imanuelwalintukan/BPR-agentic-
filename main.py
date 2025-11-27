from app import app

if __name__ == "__main__":
    # Tidak perlu inisialisasi database karena fitur database dinonaktifkan
    # Jalankan server
    app.run(debug=True, host="0.0.0.0", port=5000)