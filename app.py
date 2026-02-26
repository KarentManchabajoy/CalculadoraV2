
from flask import Flask, request, render_template

app = Flask(__name__)



@app.route("/")
def home():
    return render_template("inicio.html")

@app.route("/suma", methods=["GET", "POST"])
def sumar():
    if request.method == "POST":
        if not request.form.get("numero1") or not request.form.get("numero2"):
            return f"Por favor, ingrese dos números válidos."
        else:
            numero1 = float(request.form.get("numero1"))
            numero2 = float(request.form.get("numero2"))
            resultado = numero1 + numero2
            return render_template("suma.html", resultado=resultado)
    return render_template("suma.html")

@app.route("/division", methods=["GET", "POST"])
def dividir():
    if request.method == "POST":
        if not request.form.get("numero1") or not request.form.get("numero2"):
            return f"Por favor, ingrese dos números válidos."
        else:
            numero1 = float(request.form.get("numero1"))
            numero2 = float(request.form.get("numero2"))
            if numero2 == 0:
                return f"Error: No se puede dividir entre cero, ingresa otro número válido."
            resultado = numero1 / numero2
            return render_template("division.html", resultado=resultado)
    return render_template("division.html")


if __name__=="__main__":
    app.run(debug=True)