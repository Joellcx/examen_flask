from flask import Flask, render_template, request

app = Flask(__name__)

# Banco de 20 preguntas
preguntas = [
    # 10 preguntas opción múltiple a,b,c,d
    {
        "tipo": "multiple",
        "enunciado": "¿Qué lenguaje se usa para la estructura de una página web?",
        "a": "CSS",
        "b": "HTML",
        "c": "JavaScript",
        "d": "Python",
        "correcta": "b"
    },
    {
        "tipo": "multiple",
        "enunciado": "¿Cuál sirve para dar estilos y colores?",
        "a": "CSS",
        "b": "HTML",
        "c": "SQL",
        "d": "Jinja",
        "correcta": "a"
    },
    {
        "tipo": "multiple",
        "enunciado": "¿Cuál permite la interactividad en el navegador?",
        "a": "SQL",
        "b": "HTML",
        "c": "JavaScript",
        "d": "Flask",
        "correcta": "c"
    },
    {
        "tipo": "multiple",
        "enunciado": "¿Qué es Flask?",
        "a": "Lenguaje de base de datos",
        "b": "Framework de Python para web",
        "c": "Lenguaje de marcado",
        "d": "Editor de código",
        "correcta": "b"
    },
    {
        "tipo": "multiple",
        "enunciado": "¿Qué extensión tienen los archivos HTML?",
        "a": ".py",
        "b": ".css",
        "c": ".html",
        "d": ".js",
        "correcta": "c"
    },
    {
        "tipo": "multiple",
        "enunciado": "¿Con cuál etiqueta cerramos el cuerpo de la página?",
        "a": "</body>",
        "b": "</head>",
        "c": "</html>",
        "d": "</title>",
        "correcta": "a"
    },
    {
        "tipo": "multiple",
        "enunciado": "¿url_for sirve en Jinja para?",
        "a": "Conectar base de datos",
        "b": "Generar rutas y archivos estáticos",
        "c": "Crear variables de Python",
        "d": "Editar archivos",
        "correcta": "b"
    },
    {
        "tipo": "multiple",
        "enunciado": "¿Qué comando sirve para ejecutar nuestro proyecto Flask?",
        "a": "py app.py",
        "b": "ejecutar",
        "c": "correr.py",
        "d": "html run",
        "correcta": "a"
    },
    {
        "tipo": "multiple",
        "enunciado": "¿Dónde van las plantillas HTML en Flask?",
        "a": "static",
        "b": "templates",
        "c": "css",
        "d": "js",
        "correcta": "b"
    },
    {
        "tipo": "multiple",
        "enunciado": "¿Cuál es el símbolo para comentar en CSS?",
        "a": "//",
        "b": "/* */",
        "c": "#",
        "d": "<!-- -->",
        "correcta": "b"
    },
    # 5 preguntas Verdadero / Falso
    {
        "tipo": "vf",
        "enunciado": "Flask es un lenguaje de programación.",
        "correcta": "falso"
    },
    {
        "tipo": "vf",
        "enunciado": "HTML sirve para poner títulos, párrafos e imágenes.",
        "correcta": "verdadero"
    },
    {
        "tipo": "vf",
        "enunciado": "JavaScript solo funciona dentro de Python.",
        "correcta": "falso"
    },
    {
        "tipo": "vf",
        "enunciado": "Podemos usar Jinja dentro de archivos HTML.",
        "correcta": "verdadero"
    },
    {
        "tipo": "vf",
        "enunciado": "Los archivos CSS van dentro de la carpeta templates.",
        "correcta": "falso"
    },
    # 5 preguntas para completar oración
    {
        "tipo": "completar",
        "enunciado": "La carpeta ______ guarda los archivos HTML en Flask.",
        "correcta": "templates"
    },
    {
        "tipo": "completar",
        "enunciado": "______ es el lenguaje para dar estilos a la página web.",
        "correcta": "CSS"
    },
    {
        "tipo": "completar",
        "enunciado": "El archivo principal de nuestro proyecto se llama ______.py",
        "correcta": "app"
    },
    {
        "tipo": "completar",
        "enunciado": "La etiqueta principal de toda página web es ______.",
        "correcta": "html"
    },
    {
        "tipo": "completar",
        "enunciado": "______ es el lenguaje que da interactividad al navegador.",
        "correcta": "JavaScript"
    }
]

@app.route('/', methods=['GET', 'POST'])
def examen():
    calificacion = None
    if request.method == 'POST':
        respuestas_usuario = []
        for i in range(len(preguntas)):
            resp = request.form.get(f"pregunta_{i}", "")
            respuestas_usuario.append(resp.strip().lower())

        # Contar respuestas incorrectas
        malas = 0
        for idx, p in enumerate(preguntas):
            resp_user = respuestas_usuario[idx]
            resp_correcta = p["correcta"].lower()
            if resp_user != resp_correcta:
                malas += 1

        # Regla de calificación: valor total 2 puntos, por cada 2 malas restar 0.2
        calificacion = 2.0
        descuento = (malas // 2) * 0.2
        calificacion = calificacion - descuento
        if calificacion < 0:
            calificacion = 0

    return render_template("examen.html", preguntas=preguntas, calificacion=calificacion)

if __name__ == "__main__":
    app.run(debug=True)