from flask import Flask

app = Flask(__name__)

@app.route("/")
def default():
    return {"SERVIÇO":  "OPSTACK", "STATUS" : "ONLINE"}

@app.route("/help")
def help():
    return "Qual a sua duvida? 1- Funcionalidades 2- Desing 3- Atualizações"

if __name__ == "__main__":
    app.run()

    ##COMENTARIOS MANEIROS