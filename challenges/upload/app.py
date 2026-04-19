from flask import Flask, request, render_template_string, send_from_directory
import os
import uuid

app = Flask(__name__)

UPLOAD_DIR = "/app/uploads"
FLAG = "FLAG{FILE_UPLOAD_SUCCESS}"

os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def upload_file():
    message = ""

    if request.method == "POST":
        file = request.files.get("file")

        if not file or not file.filename:
            message = "Aucun fichier sélectionné."
        else:
            filename = file.filename

            # Vérification volontairement faible
            if ".jpg" in filename or ".png" in filename:
                saved_name = f"{uuid.uuid4()}_{filename}"
                save_path = os.path.join(UPLOAD_DIR, saved_name)
                file.save(save_path)
                message = f"Fichier envoyé avec succès : /files/{saved_name}"
            else:
                message = "Type de fichier refusé."

    return render_template_string(
        """
        <html>
        <head><title>Upload Challenge</title></head>
        <body>
            <h1>Challenge 2 - Upload de fichier malveillant</h1>
            <p>Objectif : contourner les contrôles d'upload et récupérer le flag.</p>
            <form method="post" enctype="multipart/form-data">
                <input type="file" name="file">
                <button type="submit">Upload</button>
            </form>
            <p>{{ message }}</p>
            <p>Indice : testez des extensions mixtes.</p>
        </body>
        </html>
        """,
        message=message,
    )


@app.route("/files/<path:filename>")
def serve_file(filename: str):
    return send_from_directory(UPLOAD_DIR, filename)


@app.route("/flag-file")
def flag_file():
    return FLAG


if __name__ == "__main__":
    with open(os.path.join(UPLOAD_DIR, "flag.jpg.php"), "w", encoding="utf-8") as f:
        f.write(FLAG)

    app.run(host="0.0.0.0", port=5000)