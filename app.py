from flask import Flask, render_template, request

app = Flask(__name__)

pizzas_data = [
    {"name": "Маргарита", "ingredients": "Томатний соус, моцарела, базилік", "price": 160},
    {"name": "Пепероні", "ingredients": "Моцарела, пепероні, соус", "price": 180},
    {"name": "Гавайська", "ingredients": "Шинка, ананас, моцарела", "price": 185},
    {"name": "Чотири сири", "ingredients": "Моцарела, дорблю, чеддер, пармезан", "price": 210},
    {"name": "Барбекю", "ingredients": "Курка, соус BBQ, цибуля, моцарела", "price": 195},
]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/menu")
def menu():
    sort = request.args.get("sort", "none")

    pizzas = pizzas_data.copy()

    if sort == "asc":
        pizzas.sort(key=lambda x: x["price"])
    elif sort == "desc":
        pizzas.sort(key=lambda x: x["price"], reverse=True)

    return render_template("menu.html", pizzas=pizzas, sort=sort)


if __name__ == "__main__":
    app.run(debug=True)
