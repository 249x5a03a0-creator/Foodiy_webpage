from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)
DB_PATH = "database/recipes.db"

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    db = get_db()
    # Get 8 random recipes for the "Featured" section
    featured = db.execute("SELECT * FROM recipes ORDER BY RANDOM() LIMIT 8").fetchall()
    db.close()
    return render_template("index.html", featured=featured)

@app.route("/search", methods=["POST"])
def search():
    query = request.form.get("ingredients", "").lower()
    db = get_db()
    recipes = db.execute("SELECT * FROM recipes WHERE ingredients LIKE ?", ('%' + query + '%',)).fetchall()
    db.close()
    return render_template("results.html", recipes=recipes, title=f"Results for '{query}'")

@app.route("/category/<name>")
def category(name):
    db = get_db()
    recipes = db.execute("SELECT * FROM recipes WHERE category = ?", (name,)).fetchall()
    db.close()
    return render_template("results.html", recipes=recipes, title=name)

@app.route("/recipe/<int:id>")
def recipe(id):
    db = get_db()
    recipe = db.execute("SELECT * FROM recipes WHERE id = ?", (id,)).fetchone()
    db.close()
    steps = recipe["steps"].split("\n")
    return render_template("recipe.html", recipe=recipe, steps=steps)

if __name__ == "__main__":
    app.run(debug=True)