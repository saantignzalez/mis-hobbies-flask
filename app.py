from flask import Flask

app = Flask(__name__)

@app.route("/hobbies")
def hobbies():
    hobbies = ["arreglar cosas", "salir a caminar", "Escuchar música"]
    lista_html = "<ul>"
    for hobbie in hobbies:
        lista_html += f"<li>{hobbie}</li>"
    lista_html += "</ul>"
    return f"<h1>Mis hobbies</h1>{lista_html}"

if __name__ == "__main__":
    app.run(debug=True)
