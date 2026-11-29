-- schema.sql
-- database strcture for app
-- run vita init_db.py to create dining.db

-- stores each dining hall once
CREATE TABLE IF NOT EXISTS hall (
    id INTEGER PRIMARY KEY, -- auto-numbered unique ID for each hall
    name TEXT NOT NULL UNIQUE -- hall name; required, no duplicates
);

-- stores each food category once
CREATE TABLE IF NOT EXISTS category (
    id INTEGER PRIMARY KEY, -- auto-numbered unique ID for each category
    name TEXT NOT NULL UNIQUE, -- category name; required, no duplicates
    is_dietary INTEGER NOT NULL DEFAULT 0 -- 0 = no, 1 = yes
);

-- link table: each row means this hall offers this category
CREATE TABLE IF NOT EXISTS hall_category (
    hall_id INTEGER NOT NULL, -- which hall
    category_id INTEGER NOT NULL, -- which category
    PRIMARY KEY (hall_id, category_id), -- prevents linking the same pair twice
    FOREIGN KEY (hall_id) REFERENCES hall(id), -- must match a real hall
    FOREIGN KEY (category_id) REFERENCES category(id) -- must match a real category
);
