# bring in Flask, plus the printer that fills in an HTML template
from flask import Flask, render_template

# create the app (the restaurant)
app = Flask(__name__)

# a list of dummy comments (the food in the kitchen)
comments = ["brown rice", "spinach", "mock muttun curry"]

# this view answers visitors who open the home page "/"
@app.route("/")
# name it index (we need this name later for the button step)
def index():
    # print the menu card, and hand it the list under the name "comments"
    return render_template("main_page.html", comments=comments)