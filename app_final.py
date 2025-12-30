# main Flask application for Hot Wheels Garage
# Houses routes for home page, adding cars, displaying the user's garage,
# searching for cars to add, editing comments, and deleting cars.

from flask import Flask, render_template, request, session, redirect
from flask_session import Session
from werkzeug.utils import secure_filename
import os
import re
from car_utils import load_cars, allowed_file, filter_cars
from image_utils import resize_image
from garage_utils import add_car_garage_utils, delete_car_garage_utils, edit_comment_garage_utils
from form_utils import create_car_from_form, get_search_parameters, paginate_cars, show_search_error

app = Flask(__name__)

UPLOAD_FOLDER = os.path.join("static", "uploads")

app.config["SECRET_KEY"] = "vroom-vroom-secret"
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
Session(app)

#Route: Home page with buttons to add and search for cars
@app.route("/")
def index():
	return render_template("index.html")

# Route: Add a new car to the garage
# Displays add page and handles form submission
@app.route("/add", methods = ["GET", "POST"])
def add():

	user_comment = request.form.get("userComment", "")

	if request.method == "POST":
		new_car = create_car_from_form(request, app.config["UPLOAD_FOLDER"])

		if new_car["model"]:
			add_car_garage_utils(session, new_car)

		return redirect("/garage")

	return render_template("add.html", user_comment=user_comment)

# Route: Displays user's garage
@app.route("/garage")
def garage():
	garage = session.get("garage", [])
	return render_template("garage.html", 
		cars = garage)

# Route: Delete a car from the user's garage by fetching index
@app.route("/delete/<int:index>", methods = ["POST"])
def delete_car(index):
	delete_car_garage_utils(session, index)
	return redirect("/garage")

# Route: Maintains edited comment if user edits the comment in garage
@app.route("/edit_comment/<int:index>", methods=["POST"])
def edit_comment(index):
	new_comment = request.form.get("newComment", "")
	edit_comment_garage_utils(session, index, new_comment)
	return redirect("/garage")

# Searches for cars in database and displays an error message if search is empty
@app.route("/search")
def search():
	query, filter_year, page = get_search_parameters(request)

	if show_search_error(query, filter_year):
		return render_template("search.html", cars = [], query ="", 
			error = "Please enter a search or filter by year.",
			total_pages=0, page=1)

	cars = filter_cars(load_cars(), query, filter_year)
	paged_cars, total_pages = paginate_cars(cars, page, per_page=30)
	all_cars = load_cars()
	cars = all_cars

	if not query and not filter_year:
		return render_template("search.html", cars = [], query ="", 
			error = "Please enter a search or filter by year.",
			total_pages=0, page=1)

	return render_template("search.html", cars=paged_cars,
		query=query, page=page,
		total_pages=total_pages, error=None if cars else "No results found.")

if __name__ == '__main__':
	app.run(debug = True)