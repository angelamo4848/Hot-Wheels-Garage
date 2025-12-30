HOT WHEELS GARAGE README.txt
_____________________________________

(1)

Hot Wheels Garage is an interactive Flask-based, browser-run, and session-based web application that allows users to:

- Browse and search through a database collection of Hot Wheels cars
- Filter cars by model or year when searching
- Manually add their own cars to a personal garage
- Upload images of their own cars
- Edit comments about cars in their garage
- Delete cars from their garage
_____________________________________

(2)

How to install dependencies

- pip install Flask Flask-Session Pillow
- car data may be found and downloaded from this API: https://github.com/joedots1/fast_wheels/blob/master/mongo/all_cars.json

_____________________________________

(3)

To open Hot Wheels Garage: 

- Verify the directory structure is the following:
	Hot Wheels Garage/
	|── app_final.py
	|── car_utils.py
	|── form_utils.py
	|── garage_utils.py
	|── image_utils.py
	|── data/
	|	└── all_cars.json
	|── static/
	|	└── uploads/
	|── templates/
	|	|── index.html
	|	|── add.html
	|	|── garage.html
	|	|──search.html
	|── sample_upload_picture.jpeg
	|── README.txt
	|── requirements.txt
	|── sources.txt

- Run "python app_final.py" in the terminal
- Open Guest mode in a good web browser and go to http://127.0.0.1:5000/
_____________________________________

(4)

Outputs to expect

- Home landing page houses buttons that lead to /add and /search
- "Add a new hot wheel manually" leads to the /add car, allowing users to manually add cars
	- Uploaded car photos are resized and housed in static/uploads/
-"Search for a new hot wheel to add" allows users to search models and/or filter by year
	- Taken to a paginated list of cars that match user input
- After adding a car manually or through search, users are taken to the /garage page, allowing them to view their personal garage
- Users can view their car make, model, year, series number, toy number, photos, and comments (if applicable) while in the garage
- Users may delete a car from their garage by clicking the "Delete car" button
- Users may edit pre-existing comments or add a new comment to cars in the garage by clicking the "Edit Comment" button
_____________________________________

(5)

Setup instructions and limitations

- data/all_cars.json file must exist and contain valid car data, as this is where the /search function pulls car data from
- Verify static/uploads/ folder exists, as user uploaded photos are housed here
- User data (garage session) is temporary and session based; data disappears when the browser is closed
- Hot Wheels Garage intended for local use only (development mode)
- Users may only search and filter by car model and year (more advanced filtering not supported yet)
_____________________________________

(6)

Enjoy the ride!
