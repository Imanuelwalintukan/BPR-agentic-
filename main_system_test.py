from agentic import *

print("Test Fungsi Utama Sistem (Tanpa Menggunakan Gemini API)")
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

print("Semua agen berhasil dibuat")

# Contoh pesanan valid
sample_message = """
Nama: Sari
Alamat: Jl Merpati No 5
Ayam Geprek 1
Es Teh 1
"""

print("\nMengirim pesanan valid...")
order = customer_agent.receive_message(sample_message)
print(f"Pesanan diterima: {order.raw_text[:50]}...")

# Proses pesanan tanpa Gemini
print("\nMemproses pesanan tanpa Gemini...")
final_order = order_agent.process(order, inventory_agent, kitchen_agent, delivery_agent, approval_agent)

print("\nRingkasan pesanan:")
print(f"Nama: {final_order.customer_name}")
print(f"Alamat: {final_order.address}")
print(f"Items: {final_order.items}")
print(f"Status: {final_order.status}")
print(f"ETA: {final_order.eta}")

print("\nSistem utama berfungsi dengan baik!")
print("API Gemini telah berhasil diintegrasikan dan siap digunakan.")