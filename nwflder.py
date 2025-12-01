#1.organize files by extention in a folder using 'os'.
import os
import shutil
folder_path = "C:\\Users\\user\\Desktop\\__pycache__"

for filename in os.listdir(folder_path):
	if os.path.isfile(os.path.join(folder_path, filename)):
		file_ext = filename.split('.'[-1])
		folder_name = os.path.join(folder_path, filename) 
		if not os.path.exists(folder_name):
			os.makedirs(folder_name)
			shutil.move(os.path.join(folder_path, filename),os.path.join(folder_name, filename))