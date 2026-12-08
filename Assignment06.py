# ------------------------------------------------------------------------------------------ #
# Title: Assignment06
# Desc: This assignment demonstrates using functions
# with structured error handling
# Change Log:
#   Angela Watts,1/1/2030,Created Script
# ------------------------------------------------------------------------------------------ #
import json

# Define the Data Constants and Variables
FILE_NAME: str = "Enrollments.json"

MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''
student_first_name: str = ''
student_last_name: str = ''
course_name: str = ''
students: list = []
file = None

class FileProcessor:
    """A collection of processing layer functions that work with JSON files"""

    @staticmethod
    def read_data_from_file(file_name: str, student_data: list):
        file = None
        try:
            file = open(file_name, "r")
            student_data = json.load(file)
        except Exception as e:
            IO.output_error_messages("Error: There was a problem with reading the file. \n"
                                     "Please check that the file exists and that it is in a json format.", e)
        finally:
            # Check if a file object exists and is still open
            if file is not None and file.closed == False:
                file.close()
        return student_data

    @staticmethod
    def write_data_to_file(file_name: str, student_data: list):
        file = None
        try:
            file = open(file_name, "w")
            json.dump(student_data, file, indent=2)
            print("The following data was saved to file!")
            for student in student_data:
                print(f'Student {student["FirstName"]} '
                      f'{student["LastName"]} is enrolled in {student["CourseName"]}')
        except Exception as e:
            IO.output_error_messages("Error: There was a problem with writing to the file. \n"
                                     "Please check that the file is not open by another program.", e)
        finally:
            # Check if a file object exists and is still open
            if file is not None and file.closed == False:
                file.close()

class IO:
    """A collection of presentation layer functions that manage user input and output"""

    @staticmethod
    def output_error_messages(message: str, e: Exception = None):
        """This function displays a custom error messages to the user """
        print(message)
        print("-- Technical Error Message -- ")
        print(e.__doc__)
        print(e.__str__())

    @staticmethod
    def output_menu(menu: str):
        """This function displays the menu of choices to the user """
        print()
        print(MENU)
        print()

    @staticmethod
    def input_menu_choice(message: str):
        """This function gets a menu choice from the user
        :return: string with the users choice"""
        try:
            choice = input(message)
            if choice not in ("1", "2", "3", "4"):
                raise Exception("Please, choose only 1, 2, 3, or 4")
        except Exception as e:
            IO.output_error_messages(e.__str__())
        return choice

    @staticmethod
    def output_student_courses(student_data: list):
        """ This function displays the data previously entered by the user(s)"""
        print("-" * 50)
        for student in student_data:
            print(f'{student["FirstName"]}, 'f'{student["LastName"]}, '
                  f'{student["CourseName"]}')
        print("-" * 50)

    @staticmethod
    def input_student_data(student_data: list):
        """This function gets the first name, last name, and course name from the user
        :return: string with the first name, last name, and course name"""
        try:
            student_first_name = input("Enter the student's first name: ")
            if not student_first_name.isalpha():
                raise ValueError("The first name should not contain numbers.")
            student_last_name = input("Enter the student's last name: ")
            if not student_last_name.isalpha():
                raise ValueError("The last name should not contain numbers.")
            course_name = input("Please enter the name of the course: ")
            student = {"FirstName": student_first_name,
                            "LastName": student_last_name,
                            "CourseName": course_name}
            student_data.append(student)
            print(f"You have registered {student_first_name} {student_last_name} for {course_name}.")
        except ValueError as e:
            IO.output_error_messages("Error: There was a problem with your entered data", e)
        except Exception as e:
            IO.output_error_messages("Error: There was a problem with your entered data", e)
        return student_data

students = FileProcessor.read_data_from_file(file_name=FILE_NAME, student_data=students)

# Present and Process the data
while (True):

    # Present the menu of choices
    IO.output_menu(menu=MENU)

    menu_choice = IO.input_menu_choice("Please enter your menu choice number:")

    # Input user data
    if menu_choice == "1":
        IO.input_student_data(student_data=students)
        continue

    # Present the current data
    elif menu_choice == "2":
        IO.output_student_courses(student_data=students)
        continue

    # Save the data to a file
    elif menu_choice == "3":
        FileProcessor.write_data_to_file(FILE_NAME, student_data=students)
        continue

    # Stop the loop
    elif menu_choice == "4":
        break  # out of the loop
    else:
        print("Please only choose option 1, 2, or 3")

print("Program Ended")
