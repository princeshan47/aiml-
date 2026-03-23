from flask import render_template
import os
import pandas as pd
from flask import Flask, request, jsonify, send_from_directory

# Correctly configure the static folder and URL path
app = Flask(__name__, template_folder='templates', static_folder='static', static_url_path='')

# The Excel file is now also served from the root, but managed by the API
EXCEL_FILE = 'static/video_game_sales_processed.xlsx'

@app.route('/')
def index():
    # Serve index.html from the templates folder manually if render_template fails
    return send_from_directory('templates', 'index.html')

@app.route('/api/data')
def get_data():
    try:
        if not os.path.exists(EXCEL_FILE):
            return jsonify({"error": "Excel file not found on server."}), 404
        
        df = pd.read_excel(EXCEL_FILE)
        data = df.to_dict(orient='records')
        return jsonify(data)
    except Exception as e:
        return jsonify({"error": f"Error reading Excel file: {str(e)}"}), 500

@app.route('/save', methods=['POST'])
def save_data():
    try:
        data = request.json
        if not data:
            return jsonify({"error": "No data provided"}), 400
        
        df = pd.DataFrame(data)
        df.to_excel(EXCEL_FILE, index=False)
        
        return jsonify({"message": f"Successfully saved to {EXCEL_FILE}"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# The generic static file route is no longer needed because
# static_url_path='' handles it automatically.

if __name__ == '__main__':
    app.run(port=8001, debug=True)
