import subprocess
import os
from pathlib import Path
from natsort import natsorted

os.system("cls")

def perform_command(command:str) -> int:
    try:
        out = subprocess.run(
            ["powershell", "-c", command],
            check=True
        )
    except subprocess.CalledProcessError as comm_err_1:
        print(f"Error - comm_err_1: {comm_err_1}")
        return -1
    return out.returncode

def get_order_number(folder_name:str) -> int:
    digit = [char for char in folder_name if char.isdigit()]
    d = int(str(''.join(digit)))
    return d

def create_cargo(folder_name:str = None) -> None:
    # get folder only
    FOLDERS = [folder for folder in natsorted(os.listdir()) if Path(folder).is_dir()]
    PREFIX = '_'
    COMMAND = f"cargo new "

    # to handle if the folder does not exist
    if not FOLDERS:
        FIRST_FOLDER = f"{PREFIX}1{folder_name}"
        _COMMAND = COMMAND + FIRST_FOLDER
        status = perform_command(_COMMAND)
        if status == 0:
            print(f"CARGO PROJECT CREATED SUCCESFULLY: {status}")
        else:
            print(f"THE CREATION OF CARGO PROJECT FAILED: {status}")
        return

    # to get the last folder name
    LAST_FOLDER = FOLDERS[-1]
    LAST_NUMBER = get_order_number(LAST_FOLDER)
    LAST_NUMBER += 1
    _COMMAND = f"{COMMAND}_{LAST_NUMBER}{folder_name}"
    status = perform_command(_COMMAND)

    if status == 0:
        print(f"CARGO PROJECT CREATED SUCCESFULLY: {status}")
    else:
        print(f"THE CREATION OF CARGO PROJECT FAILED: {status}")
    return        

class Input:
    def __init__(self):
        self.is_valid = True
        self.dir_ = str()
        self._validate()

    def _validate(self):
        dirname = str()
        while True:
            dirname = self._get_input()
            if not dirname:
                print("FOLDER NAME CANNOT BE AN EMPTY STRING")
                continue
            
            if self._contain_number(dirname):
                print("NO GOOD TO INPUT NUMBER IN FOLDER NAME")
                print("FOLDER NAME IS FORMATTED AUTOMATICALLY")
                continue

            break

        if ord(dirname[0]) < ord('A') or ord(dirname[0]) > ord('Z'):
            dirname = dirname.capitalize()            

        self.dir_ = dirname

    def _get_input(self) -> str:
        dirname = input("ENTER FOLDER NAME >> ")
        return dirname

    def _contain_number(self, dirname:str) -> bool:
        digits = [char for char in dirname if char.isdigit()]
        if len(digits) != 0:
            return True
        return False


if __name__ == "__main__":
    inp = Input()
    foldername = inp.dir_

    create_cargo(foldername)    