from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>gooddsafjadsfjdlkas bye</p>"

@app.route('/hello/')
def hello_world1():
    return 'Hi my name is someone'

# if __name__ == "__main__":
#     app.run(debug=True)