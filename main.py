import os
from flask import Flask, render_template, request, redirect, url_for, send_from_directory

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
CATEGORIES = ["images", "documents", "videos"]

# Création des sous-dossiers automatiquement
for cat in CATEGORIES:
    os.makedirs(os.path.join(UPLOAD_FOLDER, cat), exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        # Récupérer la catégorie choisie
        category = request.form.get("category")
        if not category or category not in CATEGORIES:
            return "Catégorie invalide"

        if "file" not in request.files:
            return "Pas de fichier envoyé"
        file = request.files["file"]
        if file.filename == "":
            return "Nom de fichier vide"

        filepath = os.path.join(UPLOAD_FOLDER, category, file.filename)
        file.save(filepath)
        return redirect(url_for("home"))

    # Lister les fichiers par catégories
    files_by_category = {}
    for cat in CATEGORIES:
        path = os.path.join(UPLOAD_FOLDER, cat)
        files_by_category[cat] = os.listdir(path)
    return render_template("index.html", files_by_category=files_by_category)

@app.route("/delete/<category>/<filename>")
def delete_file(category, filename):
    filepath = os.path.join(UPLOAD_FOLDER, category, filename)
    if os.path.exists(filepath):
        os.remove(filepath)
    return redirect(url_for("home"))

@app.route("/download/<category>/<filename>")
def download_file(category, filename):
    folder = os.path.join(UPLOAD_FOLDER, category)
    return send_from_directory(folder, filename, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
