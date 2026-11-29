# Purdue Dining Recommender

A Flask web app that recommends the Purdue dining hall that best matches the foods you like.

## The Problem

Each Purdue dining court serves different kinds of food, so deciding where to eat means opening the Purdue Dining app and scrolling through every hall's menu to compare them. This project aims to save that time: instead of comparing menus yourself, you tell the app which foods you like, and it points you to the dining hall that fits best.

## How It Works

The Purdue Dining Recommender is a Flask web app backed by a SQLite database. The database stores each dining hall, each food category, and which categories each hall offers. Because many halls share categories, the data lives in three tables: `hall`, `category`, and a `hall_category` link table that connects them.

When a student visits the site, their browser sends a request to a Flask route in `app.py`. The route opens a connection to `dining.db`, runs a SQL query, and passes the results to a Jinja template. The template builds the HTML page, which Flask sends back to the browser. For example, the `/halls` page joins the three tables, groups the categories under each hall, and displays them in an accordion.

The database is built by `init_db.py`, which runs `schema.sql` (the table structure) and then `seed.sql` (the dining halls, categories, and links). The `dining.db` file isn't committed to the repository, so it has to be created once during setup.

**Planned:** a recommender that lets users pick categories they like, gives each hall a match score based on how many of those categories it offers, and ranks the halls from best to worst match.
![System diagram](docs/SystemDiagramDiningRecommender.drawio.png)

## Tech Stack

- **Language:** Python
- **Framework:** Flask
- **Database:** SQLite (via the built-in sqlite3 module)
- **Frontend:** HTML, Jinja templates, Bootstrap 5 (via CDN)
- **Tools:** Git/GitHub, VS Code

## Setup

1. git clone https://github.com/dailati1/purdue-dining-recommender/edit/main/README.md
2. cd purdue-dining-recommender
3. python -m venv venv
4. source venv/bin/activate (Windows: venv\Scripts\activate)
5. pip install -r requirements.txt
6. python init_db.py
7. python app.py
   
After starting the app, open http://127.0.0.1:5000 and this will be the website the app is running

Note: I used python3 since python was not working for me.

## Example

Visiting `http://127.0.0.1:5000/halls` shows every dining hall with the food categories it offers.

![Dining halls page](docs/halls-page.png)

**Input:** open the `/halls` page and expand the Earhart panel.

**Output:** a list of Earhart's categories (for example: Asian, Grill, Pizza, Salad Bar, Vegetarian).

## Roadmap

### Core features
- [x] Store information about Purdue dining halls
- [x] Store food categories available at each dining hall
- [x] Basic website navigation and layout
- [ ] Create a form where users select food preferences
- [ ] Compare user preferences to dining hall categories
- [ ] Recommend the best dining halls based on matches
- [ ] Display recommendation results and match scores

### Schedule features
- [ ] Save favorite dining halls
- [ ] View recommendation history
- [ ] Add dietary restrictions
- [ ] Display menu item details
- [ ] Improve recommendation algorithm with weighted preferences
- [ ] Mobile-friendly design
- [ ] User accounts and login system
