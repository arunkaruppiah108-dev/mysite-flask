# bring in Flask, plus the printer that fills in an HTML template
from flask import Flask, redirect, render_template, request, url_for

# bring in the login helpers and the password checker.
# Also importing login_user
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import check_password_hash

# bring in the database helper
from flask_sqlalchemy import SQLAlchemy

# create the app (the restaurant)
app = Flask(__name__)

# tell the app where the notebook (database file) lives
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////home/arunkaruppiah108/mysite/comments.db"

# create the database helper and connect it to our app
db = SQLAlchemy(app)

# read the secret key from the private file, so it never goes to GitHub
with open("/home/arunkaruppiah108/mysite/secret_key.txt") as key_file:
        app.secret_key = key_file.read().strip()

# create the bouncer and connect it to our app
login_manager = LoginManager()
login_manager.init_app(app)

# describe one guest as a row in a notebook table, not just in the code
class User(UserMixin, db.Model):
    # the name of the table inside comments.db
    __tablename__ = "users"
    # a number that goes up by 1 for each guest (the main identifier)
    id = db.Column(db.Integer, primary_key=True)
    # the guest's name, up to 128 letters
    username = db.Column(db.String(128))
    # the scrambled password; scrypt hashes are long, so allow up to 256 letters
    password_hash = db.Column(db.String(256))
    # compare a typed password with the scrambled one
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    # the bouncer's way to know who is who: use the username
    def get_id(self):
        return self.username

# the bouncer's way to find a guest from the name stored in the wristband
@login_manager.user_loader
def load_user(user_id):
    # look the name up in the notebook and take the first match
    return User.query.filter_by(username=user_id).first()

# describe one notebook page (a table) that stores comments
class Comment(db.Model):
    # the name of the table inside comments.db
    __tablename__ = "comments"
    # a number that goes up by 1 for each comment (the main identifier)
    id = db.Column(db.Integer, primary_key=True)
    # the comment text, up to 4096 letters
    content = db.Column(db.String(4096))

# this route now accepts two kinds of visits
@app.route("/", methods=["GET", "POST"])

# the view that answers visitors
def index():
    # if the visitor is only opening the page, show it
    if request.method == "GET":
        # ask the notebook for every saved comment and hand them to the page
        return render_template("main_page.html", comments=Comment.query.all())
    # a POST has arrived: only guests with a wristband may write a comment
    if not current_user.is_authenticated:
        # no wristband: send them back to the home page and save nothing
        return redirect(url_for('index'))
    # make a new notebook entry from the typed text
    comment = Comment(content=request.form["contents"])
    # put the entry on the pile
    db.session.add(comment)
    # write the entry into the notebook for good
    db.session.commit()
    #show the page again so the new comment appears
    return redirect(url_for('index'))

# a new route for the login page, which accepts opening it and sending the form
@app.route("/login/", methods=["GET", "POST"])
# the view that answers visitors at /login/
def login():
    # if the visitor is only opening the page, show the door with no warning
    if request.method == "GET":
        return render_template("login_page.html", error=False)
    # otherwise the form was sent: check the typed username and password
    # look the guest up by the typed username
    user = User.query.filter_by(username=request.form["username"]).first()
    # unknown name, or a wrong password: show the red warning
    if user is None or not user.check_password(request.form["password"]):
        return render_template("login_page.html", error=True)
    # right details: give the guest a wristband (a login cookie)
    login_user(user)
    # then send them to the home  page
    return redirect(url_for('index'))

# a new route that takes the wristband away (only works if you are logged in)
@app.route("/logout/")
#the bouncer only lets logged-in guests use this route
@login_required
def logout():
    # take the wristband (login cookie) away;
    logout_user()
    # then send the visitor back to the home page
    return redirect(url_for('index'))
