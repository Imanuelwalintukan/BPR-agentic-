import json
import sqlite3
import random
from datetime import datetime
import google.generativeai as genai
from config import GEMINI_API_KEY

# ======================================================
#   GEMINI API CONFIGURATION
# ======================================================

# Configure Gemini API
try:
    if GEMINI_API_KEY:
        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel(model_name="gemini-1.5-flash")
    else:
        model = None
except Exception as e:
    print(f"⚠️ Gagal menginisialisasi model Gemini: {e}")
    model = None

# ======================================================
#   DATABASE INITIALIZATION
# ======================================================

def init_db():
    """Initializes the database and creates tables if they don't exist."""
    with sqlite3.connect("els_kitchen.db") as conn:
        cur = conn.cursor()
        # Create inventory table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS inventory (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                item_name TEXT UNIQUE,
                stock INTEGER
            )
        """)
        # Create orders table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_name TEXT,
                address TEXT,
                pickup_method TEXT,
                items_json TEXT,
                invalid_items_json TEXT,
                status TEXT,
                eta INTEGER,
                created_at TEXT
            )
        """)
        # Insert default stock if empty
        cur.execute("SELECT COUNT(*) FROM inventory")
        if cur.fetchone()[0] == 0:
            default_stock = [
                ("ayam geprek", 20), ("nasi goreng", 15), ("mie goreng", 10),
                ("es teh", 30), ("es jeruk", 25)
            ]
            cur.executemany("INSERT INTO inventory (item_name, stock) VALUES (?, ?)", default_stock)
            conn.commit()
            print("Database diinisialisasi dengan stok default.")

# ======================================================
#   CORE AI LOGIC
# ======================================================

def get_menu_and_stock():
    """Fetches the current menu and stock from the database."""
    with sqlite3.connect("els_kitchen.db") as conn:
        conn.row_factory = sqlite3.Row
        cur = conn.cursor()
        cur.execute("SELECT item_name, stock FROM inventory WHERE stock > 0")
        menu = {row['item_name']: row['stock'] for row in cur.fetchall()}
        return menu

def handle_customer_request(raw_message):
    """
    Processes a customer's raw message using a single, powerful AI prompt.
    """
    logs = [f"System: Menganalisis pesan: '{raw_message[:50]}'"]

    if not model:
        logs.append("System: ⚠️ Error - Model AI tidak aktif. Periksa konfigurasi API Key.")
        return {"logs": logs, "status": "failed"}

    menu = get_menu_and_stock()
    menu_list = list(menu.keys())
    
    prompt = f"""
    Anda adalah AI pemroses pesanan untuk restoran "Els Kitchen".
    Tugas Anda adalah menganalisis pesan pelanggan dan mengubahnya menjadi output JSON yang terstruktur.

    Menu yang tersedia hari ini: {menu_list}

    Pesan Pelanggan:
    ---
    {raw_message}
    ---

    Lakukan langkah-langkah berikut:
    1.  Ekstrak nama pelanggan ("customer_name"). Jika tidak ada, gunakan "Pelanggan".
    2.  Ekstrak alamat pengiriman ("address"). Jika tidak ada, biarkan null.
    3.  Identifikasi item yang dipesan dan jumlahnya.
    4.  Bandingkan item yang dipesan dengan menu yang tersedia.
        -   Item yang ada di menu masukkan ke dalam objek `valid_items`.
        -   Item yang TIDAK ada di menu masukkan ke dalam objek `invalid_items`.
    5.  Tentukan metode pengambilan ("pickup_method"): Jika alamat diberikan, set ke "delivery". Jika tidak, set ke "pickup".
    6.  Tentukan status awal ("status"): Jika tidak ada item yang valid, set status ke "need_approval". Jika tidak, set ke "processing".

    Hasilkan satu objek JSON SAJA tanpa format tambahan (seperti ```json). Strukturnya harus:
    {{
      "customer_name": "...",
      "address": "..." | null,
      "pickup_method": "delivery" | "pickup",
      "valid_items": {{ "item_name": quantity, ... }},
      "invalid_items": {{ "item_name": quantity, ... }}
    }}
    """

    try:
        logs.append("AI_Agent: Mengirim permintaan ke model Gemini...")
        response = model.generate_content(prompt)
        ai_json_text = response.text.strip()
        
        # Clean the response to ensure it's valid JSON
        ai_json_text = ai_json_text.replace("```json", "").replace("```", "").strip()
        
        logs.append("AI_Agent: Menerima dan mem-parsing respons JSON.")
        data = json.loads(ai_json_text)

        status = "processing"
        eta = 0

        # Database interaction
        with sqlite3.connect("els_kitchen.db") as conn:
            cur = conn.cursor()
            
            # Check stock for valid items
            valid_items = data.get('valid_items', {})
            if not valid_items:
                status = "need_approval"
                logs.append("System: Tidak ada item valid yang ditemukan. Perlu persetujuan.")
            else:
                for item, qty in valid_items.items():
                    cur.execute("SELECT stock FROM inventory WHERE item_name=?", (item,))
                    stock_row = cur.fetchone()
                    if not stock_row or stock_row[0] < qty:
                        status = "awaiting_customer"
                        logs.append(f"System: ❌ Stok untuk '{item}' tidak mencukupi.")
                        break # Stop checking if one item is out of stock
                
                if status == "processing":
                    logs.append("System: ✅ Stok tersedia untuk semua item.")
                    # All items have enough stock, now update DB
                    for item, qty in valid_items.items():
                        cur.execute("UPDATE inventory SET stock = stock - ? WHERE item_name=?", (qty, item))
                    
                    # Calculate ETA
                    if data['pickup_method'] == 'pickup':
                        eta = 15
                        logs.append(f"System: Estimasi waktu persiapan {eta} menit.")
                    else:
                        eta = 15 + random.randint(10, 30)
                        logs.append(f"System: Estimasi waktu persiapan dan pengiriman {eta} menit.")
                    status = "accepted"

            # Save final order to DB
            cur.execute("""
                INSERT INTO orders (customer_name, address, pickup_method, items_json, invalid_items_json, status, eta, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                data.get('customer_name', 'Pelanggan'),
                data.get('address'),
                data.get('pickup_method'),
                json.dumps(data.get('valid_items', {})),
                json.dumps(data.get('invalid_items', {})),
                status,
                eta,
                datetime.now().isoformat()
            ))
            conn.commit()
            logs.append("System: Pesanan berhasil disimpan ke database.")

        # Final result for frontend
        final_result = {
            "customer_name": data.get('customer_name'),
            "address": data.get('address'),
            "pickup_method": data.get('pickup_method'),
            "items": data.get('valid_items'),
            "invalid_items": data.get('invalid_items'),
            "status": status,
            "eta": eta,
            "logs": logs,
            "menu_suggestion": "Terima kasih telah memesan! Mungkin lain kali Anda ingin mencoba Nasi Goreng Spesial kami?" # Dummy suggestion for now
        }
        return final_result

    except Exception as e:
        logs.append(f"System: ⚠️ Terjadi error: {str(e)}")
        # Try to give a useful error message to the user if it's a known issue
        if "429" in str(e):
             logs.append("System: ⚠️ Anda telah melebihi kuota API. Silakan coba lagi dalam beberapa saat.")
        return {"logs": logs, "status": "failed", "error": str(e)}

# ======================================================
#   PROGRAM DEMO
# ======================================================

if __name__ == "__main__":
    init_db()

    # Sample WA message
    raw_message = """
    Halo, saya Imanuel. Mau pesan:
    - ayam geprek 2
    - es teh 1
    - sushi 1
    Alamat saya di Unklab ya.
    """

    # Run the simplified workflow
    result = handle_customer_request(raw_message)

    # Print the structured result
    print(json.dumps(result, indent=2, ensure_ascii=False))