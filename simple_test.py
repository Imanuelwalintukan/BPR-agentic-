from agentic import *

# Inisialisasi database
init_db()

# Create agents
customer_agent = CustomerAgent()
order_agent = OrderAgent()
inventory_agent = InventoryAgent()
kitchen_agent = KitchenAgent()
delivery_agent = DeliveryAgent()
approval_agent = ApprovalAgent()
gemini_agent = GeminiAgent()  # New Gemini Agent

# Sample WA message - menggunakan pesanan yang valid
raw_message = """
Nama: Imanuel
ayam geprek 1
es teh 1
"""

order = customer_agent.receive_message(raw_message)

final_order = order_agent.process(order, inventory_agent, kitchen_agent, delivery_agent, approval_agent)

# Get menu suggestion from Gemini
suggestion = gemini_agent.suggest_menu(final_order)
print("\n===== SARAN MENU =====")
print(suggestion)

print("\n===== RINGKASAN =====")
print("Nama:", final_order.customer_name)
print("Alamat:", final_order.address)
print("Metode Pengambilan:", final_order.pickup_method)
print("Items:", final_order.items)
print("Status:", final_order.status)
print("ETA:", final_order.eta)