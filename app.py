from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__) #creates web app

def get_db(): #connect database. this is called by any function that needs the data
    connection = sqlite3.connect("dining.db") #opens connection to SQLite databse
    connection.row_factory = sqlite3.Row #lets us read columns by name instead by position
    connection.execute("PRAGMA foreign_keys = ON") #SQLite ignores foreign key rules unless this is turned on
    return connection

def get_hall_categories(): #returns dictionary mapping each hall to a list of its categories
    connection = get_db()
    rows = connection.execute("""
        SELECT hall.name AS hall_name, category.name AS category_name
        FROM hall_category
        JOIN hall ON hall.id = hall_category.hall_id
        JOIN category ON category.id = hall_category.category_id
        ORDER by hall.name
    """).fetchall()
    connection.close()
    #query returns one row per pair. 
    #this groups rows into a dictionary of lists
    hall_dict = {}
    for row in rows:
        name = row["hall_name"]
        if name not in hall_dict: #first time we see this hall, start an empty list
            hall_dict[name] = []
        hall_dict[name].append(row["category_name"])
    return hall_dict

def score_halls(chosen, hall_dict): #rank halls by user's chosen categories
    #score = number of matches
    results = []
    for hall, categories in hall_dict.items():
        matched = [c for c in categories if c in chosen]
        results.append({
            "name": hall,
            "score": len(matched),
            "matched": matched,
        })
        #highest score first
        #key=lambda: sort() to compar each result's "score"
    results.sort(key=lambda r: r["score"], reverse=True)
    return results 

def filter_halls(required, hall_dict): #keep only halls that offer ALL required dietary categories
    allowed = {}
    for hall, categories in hall_dict.items():
        # all() is True only if every required category is in this hall's list.
        # If required is empty, all() is True for every hall, so nobody is removed.
        if all(r in categories for r in required):
            allowed[hall] = categories
    return allowed

@app.route("/") #when someone visits /, run function below
def home():
    return render_template("index.html") #send back templates/index.htm

@app.route("/halls")
def halls():
    hall_dict = get_hall_categories()
    #halls = hall_dict -> variable name the template uses: halls.items()
    return render_template("halls.html", halls=hall_dict)

#GET = user visited the page
#POST = user submitted the form
@app.route("/recommend", methods=["GET", "POST"])
def recommend():
    #fetch category names for the checkboxes
    connection = get_db()
    rows = connection.execute("""SELECT name, is_dietary FROM category ORDER BY name""").fetchall()
    connection.close()
    #split categories into two groups using the is_dietary flag
    dietary_names = [r["name"] for r in rows if r["is_dietary"]]
    preference_names = [r["name"] for r in rows if not r["is_dietary"]]
    if request.method == "POST":
        chosen = request.form.getlist("categorynames")  #foods the user likes
        required = request.form.getlist("required")     #dietary needs
        #only an error if the user picked neither kind
        if not chosen and not required:
            return render_template("recommend.html",
                                   dietary_names=dietary_names,
                                   preference_names=preference_names,
                                   error="Pick at least one category.")
        hall_dict = get_hall_categories()
        #remove halls missing a required dietary category BEFORE scoring
        hall_dict = filter_halls(required, hall_dict)
        results = score_halls(chosen, hall_dict)
        #only drop zero-score halls when the user picked food preferences;
        #with only dietary needs, every hall that passed the filter is a valid result
        if chosen:
            results = [r for r in results if r["score"] > 0]
        return render_template("results.html", results=results, chosen=chosen, required=required)
    return render_template("recommend.html",
                           dietary_names=dietary_names,
                           preference_names=preference_names)

if __name__ == "__main__": #only runs when I run 'python app.py' in terminal
    app.run(debug=True) #starts server