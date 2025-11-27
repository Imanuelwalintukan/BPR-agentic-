import json
import sqlite3
from flask import Flask, request, jsonify, render_template_string

# Import the new core functionality and the db initializer
from agentic import handle_customer_request, init_db

# ======================================================
#   FLASK APP
# ======================================================

app = Flask(__name__)

@app.route('/')
def index():
    # The modern chat UI template. No changes needed here.
    html_template = '''
    <!DOCTYPE html>
    <html lang="id">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Els Kitchen - Asisten AI</title>
        <style>
            :root {
                --primary-color: #4a90e2;
                --user-msg-bg: #e1f5fe;
                --agent-msg-bg: #f1f3f4;
                --bg-color: #f7f9fc;
                --text-color: #3c4043;
                --font-family: 'Segoe UI', Roboto, Arial, sans-serif;
            }
            body {
                font-family: var(--font-family);
                margin: 0;
                background-color: var(--bg-color);
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                color: var(--text-color);
            }
            .chat-container {
                width: 90%;
                max-width: 800px;
                height: 90vh;
                background-color: white;
                border-radius: 12px;
                box-shadow: 0 4px 20px rgba(0,0,0,0.1);
                display: flex;
                flex-direction: column;
                overflow: hidden;
            }
            .chat-header {
                background-color: var(--primary-color);
                color: white;
                padding: 16px 24px;
                font-size: 1.2em;
                font-weight: bold;
                border-bottom: 1px solid #ddd;
            }
            .chat-messages {
                flex-grow: 1;
                padding: 24px;
                overflow-y: auto;
                display: flex;
                flex-direction: column;
            }
            .message {
                margin-bottom: 16px;
                padding: 12px 18px;
                border-radius: 18px;
                max-width: 75%;
                line-height: 1.5;
                animation: fadeIn 0.3s ease-in-out;
            }
            @keyframes fadeIn {
                from { opacity: 0; transform: translateY(10px); }
                to { opacity: 1; transform: translateY(0); }
            }
            .user-message {
                background-color: var(--user-msg-bg);
                align-self: flex-end;
                border-bottom-right-radius: 4px;
            }
            .agent-message {
                background-color: var(--agent-msg-bg);
                align-self: flex-start;
                border-bottom-left-radius: 4px;
            }
            .agent-name {
                font-weight: bold;
                font-size: 0.8em;
                color: var(--primary-color);
                margin-bottom: 4px;
            }
            .chat-input {
                padding: 24px;
                border-top: 1px solid #e0e0e0;
                background-color: #fff;
            }
            #orderForm {
                display: flex;
            }
            #message {
                flex-grow: 1;
                border: 1px solid #ccc;
                border-radius: 20px;
                padding: 12px 18px;
                font-size: 1em;
                resize: none;
                margin-right: 12px;
            }
            #submitBtn {
                background-color: var(--primary-color);
                color: white;
                border: none;
                border-radius: 50%;
                width: 48px;
                height: 48px;
                cursor: pointer;
                font-size: 24px;
                display: flex;
                justify-content: center;
                align-items: center;
                transition: background-color 0.2s;
            }
            #submitBtn:hover {
                background-color: #357ABD;
            }
            #submitBtn:disabled {
                background-color: #cccccc;
                cursor: not-allowed;
            }
            .summary-card {
                background-color: #ffffff;
                border: 1px solid #e0e0e0;
                border-radius: 8px;
                padding: 16px;
                margin-top: 8px;
            }
            .summary-card h4 { margin-top: 0; }
            .summary-card p { margin: 4px 0; }
        </style>
    </head>
    <body>
        <div class="chat-container">
            <div class="chat-header">Asisten AI Els Kitchen</div>
            <div class="chat-messages" id="chat-messages">
                <div class="message agent-message">
                    <div class="agent-name">System</div>
                    Halo! Saya asisten AI Els Kitchen. Silakan tulis pesanan Anda.
                </div>
            </div>
            <div class="chat-input">
                <form id="orderForm">
                    <textarea id="message" rows="1" placeholder="Ketik pesanan Anda di sini..."></textarea>
                    <button type="submit" id="submitBtn">→</button>
                </form>
            </div>
        </div>

        <script>
            const form = document.getElementById('orderForm');
            const input = document.getElementById('message');
            const submitBtn = document.getElementById('submitBtn');
            const chatMessages = document.getElementById('chat-messages');

            // Auto-resize textarea
            input.addEventListener('input', () => {
                input.style.height = 'auto';
                input.style.height = (input.scrollHeight) + 'px';
            });

            form.addEventListener('submit', async function(e) {
                e.preventDefault();
                const messageText = input.value.trim();
                if (!messageText) return;

                appendMessage(messageText, 'user');
                input.value = '';
                input.style.height = 'auto';
                submitBtn.disabled = true;

                try {
                    const response = await fetch('/process_order', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ message: messageText })
                    });

                    const data = await response.json();

                    if (!response.ok) {
                        throw new Error(data.error || 'Gagal memproses permintaan.');
                    }
                    
                    await displayAgentWorkflow(data);

                } catch (err) {
                    appendMessage(`Error: ${err.message}`, 'agent', 'System');
                } finally {
                    submitBtn.disabled = false;
                }
            });

            function appendMessage(text, type, agentName = '') {
                const messageDiv = document.createElement('div');
                messageDiv.classList.add('message', type === 'user' ? 'user-message' : 'agent-message');
                
                let content = '';
                if (agentName) {
                    content += `<div class="agent-name">${agentName}</div>`;
                }
                content += text.replace(/\\n/g, '<br>');
                messageDiv.innerHTML = content;

                chatMessages.appendChild(messageDiv);
                chatMessages.scrollTop = chatMessages.scrollHeight;
            }

            async function displayAgentWorkflow(data) {
                const delay = 300; // ms delay between agent messages

                if (data.logs) {
                    for (const log of data.logs) {
                        const parts = log.split(':');
                        const agent = parts[0];
                        const logText = parts.slice(1).join(':').trim();
                        
                        await new Promise(resolve => setTimeout(resolve, delay));
                        appendMessage(logText, 'agent', agent);
                    }
                }
                
                await new Promise(resolve => setTimeout(resolve, delay));

                // Final summary message
                let summaryHtml = '<div class="summary-card">';
                summaryHtml += '<h4>Ringkasan Akhir</h4>';
                summaryHtml += `<p><strong>Status:</strong> ${data.status}</p>`;
                if (data.eta > 0) {
                    summaryHtml += `<p><strong>Estimasi Tiba:</strong> ${data.eta} menit</p>`;
                }
                if (data.customer_name) {
                    summaryHtml += `<p><strong>Nama:</strong> ${data.customer_name}</p>`;
                }
                if (data.items && Object.keys(data.items).length > 0) {
                    const itemsList = Object.entries(data.items).map(([item, qty]) => `${item} (x${qty})`).join(', ');
                    summaryHtml += `<p><strong>Pesanan:</strong> ${itemsList}</p>`;
                }
                 if (data.invalid_items && Object.keys(data.invalid_items).length > 0) {
                    const invalidItemsList = Object.entries(data.invalid_items).map(([item, qty]) => `${item} (x${qty})`).join(', ');
                    summaryHtml += `<p><strong>Item Tidak Dikenal:</strong> ${invalidItemsList}</p>`;
                }
                if (data.menu_suggestion) {
                    summaryHtml += `<hr><p><strong>Saran AI:</strong> ${data.menu_suggestion}</p>`;
                }
                summaryHtml += '</div>';

                appendMessage(summaryHtml, 'agent', 'System');
            }

        </script>
    </body>
    </html>
    '''
    return render_template_string(html_template)


@app.route('/process_order', methods=['POST'])
def process_order():
    """
    Handles the customer's message by passing it to the single AI agent
    and returns the structured result.
    """
    try:
        data = request.get_json()
        message = data.get('message', '')

        if not message:
            return jsonify({'error': 'Pesan tidak boleh kosong'}), 400

        # The entire workflow is now handled by this single function
        result = handle_customer_request(message)

        # Return the final result to the frontend
        return jsonify(result)

    except Exception as e:
        print(f"Error in /process_order endpoint: {str(e)}")
        return jsonify({'error': f'Terjadi kesalahan internal server: {str(e)}'}), 500

@app.route('/orders', methods=['GET'])
def get_orders():
    """Endpoint to get all orders from the database."""
    try:
        with sqlite3.connect("els_kitchen.db") as conn:
            conn.row_factory = sqlite3.Row
            cur = conn.cursor()
            cur.execute("SELECT * FROM orders ORDER BY created_at DESC")
            orders = [dict(row) for row in cur.fetchall()]
            return jsonify(orders)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == "__main__":
    init_db()  # Initialize the database when the app starts
    app.run(debug=True, host="0.0.0.0", port=5000)
