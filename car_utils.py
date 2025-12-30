# Utility functions for loading car data and filtering the car database.
# Also includes helper for checking allowed file upload types.

import json
import os
import re

DATA_FILE = os.path.join("data", "all_cars.json")
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def load_cars():

	"""
	Purpose:
	Loads car data from all_cars JSON file and returns
	a list of car dictionaries.

	Input:
	DATA_FILE all_cars.json file
	"""

	with open(DATA_FILE, "r", encoding="utf-8") as f:
		return json.load(f)

def allowed_file(filename):
	"""
	Purpose:
	Checks if a user-uploaded filename has an allowed extension
	and returns a boolean (True if in set, False otherwise).

	Input:
	filename(str): image of choice
	ALLOWED_EXTENSIONS(set)
	"""
	return '.' in filename and filename.rsplit('.',1)[1].lower() in ALLOWED_EXTENSIONS

def filter_cars(cars, query, filter_year):
	"""
	Purpose:
	Filters a list of car dictionaries based on user query input 
	(entering model name and/or a year filter).

	Input:
	cars(list): List of car dictionaries to be filtered
	query(str): lowercase text query to filter cars by
	filter_year(str): specified year to filter cars by

	"""
	filtered_cars = cars

	if query:
		def get_model_string(car):
			model_field = car.get("model", [])
			if isinstance(model_field, list):
				return " ".join(model_field).lower()
			elif isinstance(model_field, str):
				return model_field.lower()
			return ""
		filtered_cars = [car for car in filtered_cars if query in get_model_string(car)]
	
	if filter_year:
		filtered_cars = [car for car in filtered_cars if str(car.get("year", "")).strip() == filter_year]

	for car in filtered_cars:
		photo = car.get("photo_url")
		if isinstance(photo,list) and photo:
			photo = photo[0]
		if isinstance(photo, str):
			match = re.search(r"(.*\.(jpg|jpeg|png))", photo, re.IGNORECASE)
			if match:
				car["photo_url"] = match.group(1)
			else:
				car["photo_url"] = ""

	return filtered_cars