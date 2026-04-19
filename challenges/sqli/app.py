from flask import Flask, request, render_template_string
import sqlite3

app = Flask(__name__)

DB_PATH = "/tmp/users.db"
FLAG = "FLAG{SQL_INJECTION_SUCCESS}"


def init_db() -> None:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)"
    )
    cursor.execute("DELETE FROM users")
    cursor.execute(
        "INSERT INTO users (username, password) VALUES ('admin', 'admin123')"
    )
    conn.commit()
    conn.close()


@app.route("/", methods=["GET", "POST"])
def login():
    message = ""

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        # Vulnérabilité volontaire pour le CTF
        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"

        try:
            cursor.execute(query)
            user = cursor.fetchone()
            if user:
                message = f"Connexion réussie. Flag: {FLAG}"
            else:
                message = "Échec de connexion."
        except Exception as exc:
            message = f"Erreur SQL: {exc}"
        finally:
            conn.close()

    return render_template_string(
        """
        <html>
        <head><title>SQL Injection Challenge</title></head>
        <body>
            <h1>Challenge 1 - Injection SQL</h1>
            <p>Objectif : contourner l'authentification.</p>
            <form method="post">
                <label>Username:</label><br>
                <input type="text" name="username"><br><br>
                <label>Password:</label><br>
                <input type="text" name="password"><br><br>
                <button type="submit">Login</button>
            </form>
            <p>{{ message }}</p>
        </body>
        </html>
        """,
        message=message,
    )


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)