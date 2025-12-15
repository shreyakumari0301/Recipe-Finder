import json
import sqlite3
import os

with open('US_recipes.json', "r", encoding="utf-8") as f:
        data = json.load(f)

conn = sqlite3.connect("data.db")
cursor = conn.cursor()
for i in data.values():
    rating = i.get('rating')
    if rating == "NaN":
        rating = None
    prep_time = i.get('prep_time')
    if prep_time == "NaN":
        prep_time = None
    cook_time = i.get('cook_time')
    if cook_time == "NaN":
        cook_time = None
    total_time = i.get('total_time')
    if total_time == "NaN":
        total_time = None
    
    cursor.execute("""
        INSERT INTO recipes (
            cuisine, title, rating, prep_time, cook_time, total_time, description, nutrients, serves
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        i.get('cuisine'),
        i.get('title'),
        rating,
        prep_time,
        cook_time,
        total_time, 
        i.get('description'),
        json.dumps(i.get('nutrients')),  
        i.get('serves')
    ))

conn.commit()
conn.close()

print("Data inserted successfully.")


