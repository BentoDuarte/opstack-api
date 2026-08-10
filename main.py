from flask import Flask

app = Flask(__name__)

@app.route("/")
def default():
    return {"SERVIÇO":  "OPSTACK", "STATUS" : "ONLINE"}

if __name__ == "__main__":
    app.run()