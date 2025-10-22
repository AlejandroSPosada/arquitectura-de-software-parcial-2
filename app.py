from flask import Flask, jsonify

app = Flask(__name__)

def factorial(n):
    if n == 0 or n == 1:
        return 1
    f = 1
    for i in range(2, n + 1):
        f *= i
    return f

@app.route('/factorial/<int:num>', methods=['GET'])
def calcular_factorial(num):
    fact = factorial(num)
    etiqueta = "par" if fact % 2 == 0 else "impar"

    respuesta = {
        "numero_recibido": num,
        "factorial": fact,
        "etiqueta": etiqueta
    }

    return jsonify(respuesta)

if __name__ == '__main__':
    app.run(debug=True)
