# Purdue Dining Recommender

A Flask web app that recommends the Purdue dining hall that best matches the foods you like.

## The Problem

Each Purdue dining court serves different kinds of food, so deciding where to eat means opening the Purdue Dining app and scrolling through every hall's menu to compare them. This project aims to save that time: instead of comparing menus yourself, you tell the app which foods you like, and it points you to the dining hall that fits best.

## How It Works

The Purdue Dining Recommender is a Flask web app backed by a SQLite database. The database stores each dining hall, each food category, and which categories each hall offers. Because many halls share categories, the data lives in three tables: `hall`, `category`, and a `hall_category` link table that connects them.

When a student visits the site, their browser sends a request to a Flask route in `app.py`. The route opens a connection to `dining.db`, runs a SQL query, and passes the results to a Jinja template. The template builds the HTML page, which Flask sends back to the browser. For example, the `/halls` page joins the three tables, groups the categories under each hall, and displays them in an accordion.

The database is built by `init_db.py`, which runs `schema.sql` (the table structure) and then `seed.sql` (the dining halls, categories, and links). The `dining.db` file isn't committed to the repository, so it has to be created once during setup.

Users pick the food categories they like, and each hall gets a score equal to the number of those categories it offers. Halls are ranked from best to worst match, and halls that match none of the chosen categories are left out of the results. Each result also lists the categories that matched, so you can see why a hall was recommended. 

Users can also mark dietary needs (Vegetarian, Vegan, Gluten-Free) as required. Before scoring, any hall that doesn't offer every required category is removed, so a restriction excludes a hall entirely instead of just lowering its score. Dietary options are based on category data entered by hand, so anyone with a food allergy should check with the dining court directly.

Users can also mark dietary needs (Vegetarian, Vegan, Gluten-Free) as required. Before scoring, any hall that doesn't offer every required category is removed, so a restriction excludes a hall entirely instead of just lowering its score. Dietary options are based on category data entered by hand, so anyone with a food allergy should check with the dining court directly.

![System diagram](docs/systemdiagram.png)

## Tech Stack

- **Language:** Python
- **Framework:** Flask
- **Database:** SQLite (via the built-in sqlite3 module)
- **Frontend:** HTML, Jinja templates, Bootstrap 5 (via CDN)
- **Data:** Dining hall categories entered by hand based on Purdue dining court menus and student experience (stored in `seed.sql`)
- **Tools:** Git/GitHub, VS Code

## Setup

1. Clone the repo and enter the folder:
   ```
   git clone https://github.com/dailati1/purdue-dining-recommender.git
   cd purdue-dining-recommender
   ```
2. Create and activate a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate        # Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Build the database (run once; creates `dining.db`):
   ```
   python init_db.py
   ```
5. Start the app:
   ```
   python app.py
   ```
6. Open http://127.0.0.1:5000 in your browser.

**Note:** if `python` isn't found on your system, use `python3` instead (for example, `python3 -m venv venv`).

## Example

Visit `http://127.0.0.1:5000/recommend`, check the foods you like, and click submit.

**Input:** Dietary need: Gluten-Free. Foods you like: Pizza

![Recommendation form](docs/recommender-page.png)

**Output:** only halls that offer Gluten-Free are shown, ranked by how many liked foods they match, with the matched categories listed on each card.

![Recommendation results with dietary filter](docs/results-dietary.png)

## Roadmap

### Core features
- [x] Store information about Purdue dining halls
- [x] Store food categories available at each dining hall
- [x] Basic website navigation and layout
- [x] Create a form where users select food preferences
- [x] Compare user preferences to dining hall categories
- [x] Recommend the best dining halls based on matches
- [x] Display recommendation results and match scores

### Schedule features
- [ ] Save favorite dining halls
- [ ] View recommendation history
- [x] Add dietary restrictions
- [ ] Display menu item details
- [ ] Improve recommendation algorithm with weighted preferences
- [ ] Mobile-friendly design
- [ ] User accounts and login system
- [ ] Pull real menu data and map menu items to categories automatically

## Video
https://youtu.be/HA1_h4VJafw
