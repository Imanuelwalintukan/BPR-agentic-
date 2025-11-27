from agentic import *

print("Menguji Integrasi API Gemini...")
print("="*40)

# Create agents
customer_agent = CustomerAgent()
gemini_agent = GeminiAgent()  # New Gemini Agent

# Sample WA message
raw_message = """
Nama: Imanuel
ayam geprek 1
es teh 1
"""

print("Mengirim pesan pelanggan...")
order = customer_agent.receive_message(raw_message)

print("Mencoba menggunakan Gemini Agent...")
suggestion = gemini_agent.suggest_menu(order)
print("\n===== SARAN MENU =====")
print(suggestion)

print("\n===== INFO PESANAN =====")
print("Nama:", order.customer_name)
print("Alamat:", order.address)
print("Items:", order.items)
print("Status:", order.status)

print("\nTest selesai!")
print("Catatan: Untuk menggunakan fungsi lengkap dengan database, pastikan untuk:")
print("1. Menggunakan API key yang valid di .env")
print("2. Memastikan tidak ada proses lain yang menggunakan database")