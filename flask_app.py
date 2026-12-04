# bring in Flask, plus the printer that fills in an HTML template
from flask import Flask, redirect, render_template, request, url_for

# bring in the database helper
from flask_sqlalchemy import SQLAlchemy

# create the app (the restaurant)
app = Flask(__name__)

# tell the app where the notebook (database file) lives
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////home/arunkaruppiah108/mysite/comments.db"

# create the database helper and connect it to our app
db = SQLAlchemy(app)

# describe one notebook page (a table) that stores comments
class Comment(db.Model):
    # the name of the table inside comments.db
    __tablename__ = "comments"
    # a number that goes up by 1 for each comment (the main identifier)
    id = db.Column(db.Integer, primary_key=True)
    # the comment text, up to 4096 letters
    content = db.Column(db.String(4096))

# ???CAN WE REMOVE the comments list as we now have the database?
# >>We'll delete the list in F4 when the dBase concurrently gets provisioned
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