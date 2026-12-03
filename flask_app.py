# bring in Flask, plus the printer that fills in an HTML template
from flask import Flask, redirect, render_template, request, url_for

# create the app (the restaurant)
app = Flask(__name__)

# a list of dummy comments (the food in the kitchen)
comments = ["brown rice", "spinach", "mock mutton curry"]

# this route now accepts two kinds of visits
@app.route("/", methods=["GET", "POST"])
# the view that answers visitors
def index():
    # if the visitor is only opening the page, show it with the list
    if request.method == "GET":
        return render_template("main_page.html", comments=comments)
    # otherwise the button was pressed, so read the typed text and add it to the list
    comments.append(request.form['contents'])
    # then show the page again so the new comment appears
    return redirect(url_for('index'))