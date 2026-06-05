from flask import Flask, render_template
import sqlite3
import requests

app = Flask(__name__)

conn = sqlite3.connect('quotes.db')
c = conn.cursor()

c.execute('''
CREATE TABLE IF NOT EXISTS history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    quote TEXT
)
''')

conn.commit()
conn.close()

@app.route('/')
def home():

    response = requests.get(
        "https://dummyjson.com/quotes/random"
    )

    data = response.json()

    quote = data["quote"]

    conn = sqlite3.connect('quotes.db')
    c = conn.cursor()

    c.execute(
        "INSERT INTO history (quote) VALUES (?)",
        (quote,)
    )

    conn.commit()

    c.execute(
        "SELECT * FROM history ORDER BY id DESC"
    )

    history = c.fetchall()

    conn.close()

    return render_template(
        'index.html',
        quote=quote,
        history=history
    )

if __name__ == '__main__':
    app.run(debug=True)