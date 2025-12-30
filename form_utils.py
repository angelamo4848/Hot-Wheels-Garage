# Utility functions for processing form data and retrieving search parameters.
# Additional functions also paginate the cars appropriately and display 
# necessary error messages.
# Intended to modularize app_final.py.

import os
from werkzeug.utils import secure_filename
from image_utils import resize_image
from car_utils import allowed_file

def create_car_from_form(request, upload_folder):
	"""
	Purpose:
	Extract form data from /add and return a car dictionary
	for the new garage entry (keys: model, year, photo_url, comment).

	Input:
	request(Flask Request): Flask request object
	upload_folder(str): path to uploads folder holding car photos
	"""

	model = request.form.get("carModel")
	make = request.form.get("carMake")
	year = request.form.get("carYear")
	user_comment = request.form.get("userComment", "")
	photo = None

	if "carPhoto" in request.files:
		file = request.files["carPhoto"]
		if file and allowed_file(file.filename):
			filename = secure_filename(file.filename)
			file_path = os.path.join(upload_folder, filename)
			file.save(file_path)
			resize_image(file_path)

			photo = f"/static/uploads/{filename}"

	if not photo:
		photo = request.form.get("carPhoto")

	new_car = {
		"model": model,
		"make": make,
		"year": year,
		"photo_url" : photo or "",
		"comment": user_comment
	}

	return new_car

def get_search_parameters(request):
	"""
	Purpose:
	Extract necessary query parameters to search
	and control pagination, returns tuple of (query, filter_year, page).

	query(str): lowercase search query
	filter_year(str): string containing the filtered year
	page(int): page number

	Input:
	request(Flask Request): Flask request object

	"""
	query = (request.args.get("q") or "").lower()
	filter_year = request.args.get("year", "").strip()
	page = int(request.args.get("page", 1))
	return query, filter_year, page

def paginate_cars(cars, page, per_page = 30):
	"""
	Purpose:
	Paginates a list of cars with relevant keys to display
	in search results, returns tuple of (paged_cars, total_pages).

	paged_cars(list): filtered subset of cars to display in search results
	total_pages(int): total number of pages to display, calculated
	based on number of paged_cars

	Input:
	cars(list): list of car dictionaries to paginate
	page(int): current page number
	per_page(int): number of cars per page (default 30, 3 each row)

	"""
	start = (page - 1) * per_page
	end = start + per_page
	total_pages = (len(cars) + per_page - 1) // per_page

	paged_cars = cars[start:end]
	return paged_cars, total_pages

def show_search_error(query, filter_year):
	"""
	Purpose:
	If both query and filter_year are empty, /search returns True
	(shows error message), False otherwise.

	Input:
	query(str): lowercase text search query
	filter_year(str): year filter string

	"""
	return not query and not filter_year