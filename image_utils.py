# Utility function for resizing uploaded car images for efficient storage.

from PIL import Image

def resize_image(file_path, size=(600, 400)):

	"""
	Purpose:
	Takes image located at file_path and returns a 
	resized version with a specified size.

	Input:
	file_path(string): path to image of choice
	size(tuple): specified size (width, height)
	"""

	with Image.open(file_path) as img:
		img.thumbnail(size)
		img.save(file_path)