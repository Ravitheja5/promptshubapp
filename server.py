from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)   # 🔥 Fixes CORS issue

# Path to SQLite DB (same folder)
DB_PATH = os.path.join(os.path.dirname(__file__), "prompts.db")

def get_db():
    return sqlite3.connect(DB_PATH)

@app.route("/prompts")
def get_prompts():
    # Query params
    q = request.args.get("q", "")
    category = request.args.get("category", "")
    page = int(request.args.get("page", 1))
    limit = int(request.args.get("limit", 20))
    offset = (page - 1) * limit

    conn = get_db()
    cursor = conn.cursor()

    sql = """
        SELECT title, category, text
        FROM prompts
        WHERE (title LIKE ? OR text LIKE ?)
    """
    params = [f"%{q}%", f"%{q}%"]

    if category:
        sql += " AND category = ?"
        params.append(category)

    sql += " LIMIT ? OFFSET ?"
    params.extend([limit, offset])

    cursor.execute(sql, params)
    rows = cursor.fetchall()
    conn.close()

    data = [
        {
            "title": row[0],
            "category": row[1],
            "text": row[2]
        }
        for row in rows
    ]

    return jsonify(data)

if __name__ == "__main__":
    print("🚀 Flask server running at http://127.0.0.1:5000")
    app.run(debug=True)if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

