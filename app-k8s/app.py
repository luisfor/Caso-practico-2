import os
from flask import Flask

app = Flask(__name__)
DATA_FILE = "/data/visits.txt"

@app.route("/")
def hello():
    visits = 0
    # Leer el número de visitas desde el volumen persistente
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            try:
                visits = int(f.read())
            except ValueError:
                pass
    
    visits += 1
    
    # Escribir el nuevo número en el disco persistente
    with open(DATA_FILE, "w") as f:
        f.write(str(visits))
        
    return f"""
    <html>
        <head><title>App K8s - CP2</title></head>
        <body style="font-family: sans-serif; text-align: center; margin-top: 50px;">
            <h1>Hola desde Kubernetes (AKS)!</h1>
            <p>Esta pagina ha sido visitada <strong>{visits}</strong> veces.</p>
            <p style="color: gray;">(Este dato se almacena en un Persistent Volume proporcionado por Azure)</p>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
