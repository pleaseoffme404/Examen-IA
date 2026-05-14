from flask import Flask, render_template
from consultas.procesador import ProcesadorDatos

app = Flask(__name__)

@app.route('/')
def index():
    motor = ProcesadorDatos('datos_extraidos.csv')
    
    return render_template(
        'index.html',
        stats=motor.obtener_estadisticas(),
        frecuencias=motor.generar_frecuencias(),
        grafico=motor.crear_graficos()
    )

if __name__ == '__main__':
    app.run(debug=True, port=5000)