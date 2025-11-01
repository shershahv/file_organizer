
import os
import datetime
import shutil

C_working_dir = os.getcwd()


def check_today_files():
    files_list = []
    
    for file in os.listdir(C_working_dir):
      if not os.path.isdir(file) and not file == "file_organizer.py":
        date = datetime.date.fromtimestamp(os.path.getmtime(file))
        if date == datetime.date.today():
            files_list.append(file)
    
    print(f"Files modified today: {files_list}")
    return files_list



def create_dir():
    date = str(datetime.date.today())    
    if not os.path.exists(date):
       os.mkdir(date)
    return date

def move_files(files_list,distination_dir): 
   for file in files_list:
         shutil.move(file, distination_dir)
         print(f"Moved files to {distination_dir}")




    
files = check_today_files()
dir = create_dir()
move_files(files, dir)
