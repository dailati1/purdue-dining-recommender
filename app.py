from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__) #creates web app

def get_db(): #connect database
    connection = sqlite3.connect("dining.db")
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON") #this is so we can use foreign keys
    return connection

def get_hall_categories():
    connection = get_db()
    rows = connection.execute("""
        SELECT hall.name AS hall_name, category.name AS category_name
        FROM hall_category
        JOIN hall ON hall.id = hall_category.hall_id
        JOIN category ON category.id = hall_category.category_id
        ORDER by hall.name
    """).fetchall()
    connection.close()
    hall_dict = {}
    for row in rows:
        name = row["hall_name"]
        if name not in hall_dict:
            hall_dict[name] = []
        hall_dict[name].append(row["category_name"])
    return hall_dict

@app.route("/") #when someone visits /, run function below
def home():
    return render_template("index.html") #send back templates/index.htm

@app.route("/halls")
def halls():
    hall_dict = get_hall_categories()
    return render_template("halls.html", halls=hall_dict)

@app.route("/recommend", methods=["GET", "POST"])
def recommend():
    connection = get_db()
    rows = connection.execute("""SELECT name FROM category ORDER BY name""").fetchall()
    connection.close()
    categorynames = [row["name"] for row in rows]
    if request.method == "POST":
        chosen = request.form.getlist("categorynames")
        print(chosen)
        return "got it"
    return render_template("recommend.html", categorynames=categorynames)

if __name__ == "__main__": #only runs when I run 'python app.py' in terminal
    app.run(debug=True) #starts server
