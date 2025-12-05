import os
from flask import Flask, render_template, request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, template_folder=os.path.join(BASE_DIR, "templates"))

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form["name"].strip().title()
        destination = request.form["destination"]
        budget = int(request.form["budget"])
        days = int(request.form["days"])

        msg = f"Hello {name}, welcome to journey"

        if destination == "mountain":
            destination_msg = "You selected mountain"
        elif destination == "beach":
            destination_msg = "You selected beach"
        else:
            destination_msg = "you selected unknown destination"

        if budget >= 500:
            budget_type = "luxury"
        elif 200 <= budget < 500:
            budget_type = "Good"
        elif 0 < budget < 200:
            budget_type = "budget friendly"
        else:
            budget_type = "enter proper  budget"

        total_cost = budget * days

        return render_template(
            "result.html",
            msg=msg,
            destination_msg=destination_msg,
            budget_type=budget_type,
            budget=budget,
            days=days,
            total_cost=total_cost,
        )

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
