from flask import Flask, render_template

app = Flask(__name__) #creates web app

@app.route("/") #when someone visits /, run function below
def home():
    return render_template("index.html") #send back templates/index.htm

if __name__ == "__main__": #only runs when I run 'python app.py' in terminal
    app.run(debug=True) #starts server