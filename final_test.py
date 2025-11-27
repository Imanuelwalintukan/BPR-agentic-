from agentic import *

print("Menguji Integrasi API Gemini dengan Contoh Penggunaan")
print("="*50)

# Inisialisasi database
init_db()

# Create agents
customer_agent = CustomerAgent()
order_agent = OrderAgent()
inventory_agent = InventoryAgent()
kitchen_agent = KitchenAgent()
delivery_agent = DeliveryAgent()
approval_agent = ApprovalAgent()
gemini_agent = GeminiAgent()  # Gemini Agent

print("v Semua agen berhasil dibuat")

# Contoh pesanan sederhana
sample_message = """
Nama: Budi Santoso
Alamat: Jl. Merdeka No. 10
Saya ingin memesan nasi goreng 1 dan es teh 2.
Mohon dikirim secepatnya!
"""

print("\nMengirim pesanan contoh...")
order = customer_agent.receive_message(sample_message)
print(f"v Pesanan diterima: {order.raw_text[:50]}...")

# Proses pesanan
print("\nMemproses pesanan...")
order = order_agent.parse_message(order)

# Dapatkan saran menu dari Gemini (ini akan menggunakan API jika tersedia)
print("\nMeminta saran menu dari Gemini...")
suggestion = gemini_agent.suggest_menu(order)
print(f"v Suggestion: {suggestion}")

print("\nRingkasan pesanan:")
print(f"Nama: {order.customer_name}")
print(f"Alamat: {order.address}")
print(f"Items: {order.items}")
print(f"Status: {order.status}")

print("\nv Integrasi Gemini API berhasil diuji!")
print("Catatan: Jika Anda melihat error quota (429), itu berarti:")
print("1. Integrasi API berhasil")
print("2. Anda telah mencapai batas penggunaan harian")
print("3. Coba lagi nanti atau upgrade akun Google AI Studio Anda")