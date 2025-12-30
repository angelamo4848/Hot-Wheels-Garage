# Utility functions for manipulating garage features.
# Functions support adding cars, deleting cars, and editing comments while in the garage.

def add_car_garage_utils(session, new_car):
	"""
	Purpose:
	Takes new_car information and adds it to the user's
	current garage session.

	Input:
	session(dict): Flask session
	new_car(dict): New car being added

	"""
	if "garage" not in session:
		session["garage"] = []

	session["garage"].append(new_car)
	session.modified = True


def delete_car_garage_utils(session, index):
	"""
	Purpose:
	Deletes a car at the specified index from the garage.

	Input:
	session(dict): Flask session
	index(int): Index of car to be deleted

	"""
	if "garage" in session:
		garage = session["garage"]
		if 0 <= index < len(garage):
			garage.pop(index)
			session["garage"] = garage
			session.modified = True

def edit_comment_garage_utils(session, index, new_comment):
	"""
	Purpose:
	Allow users to edit comment of car at specified index.

	Input:
	session(dict): Flask session
	index(int): Index of car whose comment to be edited
	new_comment(str): New comment

	"""
	if "garage" in session:
		garage = session["garage"]
		if 0 <= index < len(garage):
			garage[index]["comment"] = new_comment
			session["garage"] = garage
			session.modified = True