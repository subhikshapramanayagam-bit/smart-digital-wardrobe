from flask import Flask, render_template, request, redirect
import json
import os

app = Flask(__name__)
@app.route("/")
def home():
    if os.path.exists("wardrobe.json"):
        with open("wardrobe.json", "r") as file:
            my_wardrobe = json.load(file)
    else:
        my_wardrobe = []

    selected_category = request.args.get("category", "All")
    search_query = request.args.get("q", "").strip().lower()

    filtered_clothes = my_wardrobe

    # Category filter
    if selected_category != "All":
        filtered_clothes = [
            dress for dress in filtered_clothes
            if dress.get("category", "").lower() == selected_category.lower()
        ]

    # Search filter (name illa color-la match aagum)
    if search_query:
        filtered_clothes = [
            dress for dress in filtered_clothes
            if search_query in dress.get("name", "").lower()
            or search_query in dress.get("color", "").lower()
        ]

    return render_template(
        "index.html",
        clothes=filtered_clothes,
        selected_category=selected_category,
        search_query=search_query
    )

@app.route("/add", methods=["POST"])
def add_dress():
    name = request.form.get("name")
    color = request.form.get("color")
    category = request.form.get("category")
    image = request.form.get("image", "").strip()

    if os.path.exists("wardrobe.json"):
        with open("wardrobe.json", "r") as file:
            my_wardrobe = json.load(file)
    else:
        my_wardrobe = []

    new_dress = {
        "name": name,
        "color": color,
        "category": category,
        "image": image
    }

    my_wardrobe.append(new_dress)

    with open("wardrobe.json", "w") as file:
        json.dump(my_wardrobe, file, indent=4)

    return redirect("/")


@app.route("/delete/<int:index>", methods=["POST"])
def delete_dress(index):
    if os.path.exists("wardrobe.json"):
        with open("wardrobe.json", "r") as file:
            my_wardrobe = json.load(file)
    else:
        my_wardrobe = []

    if 0 <= index < len(my_wardrobe):
        my_wardrobe.pop(index)

    with open("wardrobe.json", "w") as file:
        json.dump(my_wardrobe, file, indent=4)

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)


