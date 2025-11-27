from agentic import *

def demo_gemini_integration():
    """Demo penggunaan Gemini Agent untuk memproses pesanan"""
    print("Demo Integrasi Gemini API")
    print("="*40)
    
    # Inisialisasi database
    init_db()
    
    # Buat semua agen
    customer_agent = CustomerAgent()
    order_agent = OrderAgent()
    inventory_agent = InventoryAgent()
    kitchen_agent = KitchenAgent()
    delivery_agent = DeliveryAgent()
    approval_agent = ApprovalAgent()
    gemini_agent = GeminiAgent()
    
    # Contoh pesan pelanggan yang kompleks
    sample_messages = [
        """
        Halo, saya ingin memesan makanan untuk diantar.
        Nama: Budi Santoso
        Alamat: Jl. Merdeka No.10, Jakarta
        Saya ingin memesan nasi goreng pedas 2 porsi dan es teh manis 1 gelas.
        Tolong antar secepatnya!
        """,
        """
        Nama: Siti Aminah
        Saya ingin memesan beberapa makanan untuk dibawa pulang:
        - ayam geprek 1
        - mie goreng 2
        Boleh tambah sambal banyak?
        """,
        """
        Pesan untuk pickup:
        Nama: Ahmad Fauzi
        Saya ambil sendiri ya, tidak perlu antar.
        nasi goreng 1
        es jeruk 2
        Terima kasih!
        """
    ]
    
    for i, raw_message in enumerate(sample_messages, 1):
        print(f"\nPesanan #{i}")
        print("-" * 30)

        # Buat order dari pesan pelanggan
        order = customer_agent.receive_message(raw_message)

        # Gunakan Gemini untuk memproses pesan dengan lebih pintar
        print("Menggunakan Gemini Agent untuk memproses pesan...")
        order = gemini_agent.process_message(raw_message, order)

        # Proses pesanan seperti biasa
        final_order = order_agent.process(order, inventory_agent, kitchen_agent, delivery_agent, approval_agent)

        # Dapatkan saran menu dari Gemini
        suggestion = gemini_agent.suggest_menu(final_order)

        # Tampilkan ringkasan
        print("\nRingkasan Pesanan:")
        print(f"Nama: {final_order.customer_name}")
        print(f"Alamat: {final_order.address}")
        print(f"Metode Pengambilan: {final_order.pickup_method}")
        print(f"Items: {final_order.items}")
        print(f"Status: {final_order.status}")
        print(f"ETA: {final_order.eta} menit")
        print(f"\nSuggestion: {suggestion}")
        print("\n" + "="*40)

if __name__ == "__main__":
    demo_gemini_integration()