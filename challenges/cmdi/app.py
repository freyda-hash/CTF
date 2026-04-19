from flask import Flask, request, render_template_string
import subprocess
import os

app = Flask(__name__)

FLAG_PATH = "/tmp/flag.txt"
FLAG = "FLAG{COMMAND_INJECTION_SUCCESS}"


def init_flag() -> None:
    with open(FLAG_PATH, "w", encoding="utf-8") as f:
        f.write(FLAG)


@app.route("/", methods=["GET", "POST"])
def command_injection():
    output = ""

    if request.method == "POST":
        host = request.form.get("host", "")

        try:
            # Vulnérabilité volontaire pour le CTF
            command = f"echo ping {host}"
            output = subprocess.check_output(
                command,
                shell=True,
                text=True,
                stderr=subprocess.STDOUT,
            )
        except Exception as exc:
            output = str(exc)

    return render_template_string(
        """
        <html>
        <head><title>Command Injection Challenge</title></head>
        <body>
            <h1>Challenge 3 - Injection de commande</h1>
            <p>Objectif : injecter une commande pour lire le flag.</p>
            <form method="post">
                <label>Host:</label><br>
                <input type="text" name="host" placeholder="127.0.0.1"><br><br>
                <button type="submit">Envoyer</button>
            </form>
            <pre>{{ output }}</pre>
            <p>Indice : le flag est dans un fichier local.</p>
        </body>
        </html>
        """,
        output=output,
    )


if __name__ == "__main__":
    init_flag()
    app.run(host="0.0.0.0", port=5000)