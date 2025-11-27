# ------------------------------------------------------------------------------------------ #
# Title: Assignment07_CZ
# Desc: This assignment demonstrates using functions
# with structured error handling
# Change Log: (Who, When, What)
#   RRoot,1/1/2030,Created Script
#   Czehner, 11/26/25 Modified Script
# ------------------------------------------------------------------------------------------ #
import json

# Define the Data Constants
MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''
#Define Constants
FILE_NAME: str = "Enrollments.json"


# Define the Data Variables
students: list = []  # a table of student data
menu_choice: str = ''  # Hold the choice made by the user.

class Person:  # Creates a Person Class and add the first and last name properties

    def __init__(self, first_name: str = "", last_name: str = ""):
        self.first_name = first_name
        self.last_name = last_name

    @property
    def first_name(self):
        return self.__first_name.title()

    @first_name.setter
    def first_name(self, value: str):
        if value.isalpha() or value == "":
            self.__first_name = value
        else:
            raise ValueError("The first name should not contain numbers.")

    @property
    def last_name(self):
        return self.__last_name.title()

    @last_name.setter
    def last_name(self, value: str):
        if value.isalpha() or value == "":
            self.__last_name = value
        else:
            raise ValueError("The last name should not contain numbers.")

    # String method override
    def __str__(self):
        return f"{self.first_name},{self.last_name}"

class Student(Person):
    '''
    Class representing student data objects
    '''
    def __init__(self, first_name: str = "", last_name: str = "", course_name:str = ""):
        super().__init__(first_name, last_name) #pulling from outside the class
        self.course_name = course_name


    @property
    def course_name(self):
        return self.__course_name
    @course_name.setter
    def course_name(self, value: str):
            self.__course_name = value

    # String method override
    def __str__(self):
        return f'{self.first_name} {self.last_name}, is taking {self.course_name}'


class FileProcessor:
    '''
    Processes json files io
    '''
    @staticmethod
    def read_data_from_file(file_name: str, student_data: list):
        '''
        Read data from JSON file
        '''
        try:
            file = open(file_name, 'r')
            dictionary_data = json.load(file)  # The load function returns a dictionary

            for student in dictionary_data:  # Iterates through dictionary rows for student objects
                student_object: Student = Student(first_name=student["first_name"],
                                                  last_name=student["last_name"],
                                                  course_name=student["course_name"])
                student_data.append(student_object) #appends student object to student_data list
            file.close()

        except Exception as e:
            IO.output_error_messages(message= "Error: There was a problem with reading the file.", error=e)


        finally:
            try:
                if not file.closed:
                    file.close()
            except:
                pass
        return student_data

    @staticmethod
    def write_data_to_file(file_name: str, student_data: list):
        """
        Writes data to a json file with data from a list of dictionary rows
        """
        try:
            dictionary_data: list = []
            for student in student_data:  # Convert List of Student objects to list of dictionary rows.
                student_json = {
                    "first_name": student.first_name,
                    "last_name": student.last_name,
                    "course_name": student.course_name
                }
                dictionary_data.append(student_json)

            file = open(file_name, "w")
            json.dump(dictionary_data, file, indent=4)
            file.close()

        except Exception as e:
            message = "Error: There was a problem with writing to the file.\n"
            message += "Please check that the file is not open by another program."
            _io.output_error_messages(message=message, error=e)
        finally:
            if file.closed == False:
                file.close()

class IO:
        '''
        Manages user input and output
        '''

        @staticmethod
        def output_menu(menu: str):
            """Display menu to the user"""
            print(menu)

        @staticmethod
        def input_menu_choice():
            """
            Ask user to select from the menu
            """
            choice = "0"
            try:
                choice = input("Please enter your choice: ")
                if choice not in ("1", "2", "3", "4"):  # Note these are strings
                    raise Exception("Please select a number from the menu (1-4)")
            except Exception as e:
                IO.output_error_messages("Invalid input", e)
            return choice

        @staticmethod
        def output_student_courses(student_data: list):
            """
            Display student courses
            """
            for student in student_data:
                print(f"{student.first_name} {student.last_name} {student.course_name}")

        @staticmethod
        def input_student_data(student_data: list):
            try:
                # Input the data
                student = Student()
                student.first_name = input("What is the student's first name? ")
                student.last_name = input("What is the student's last name? ")
                student.course_name = input("What is the course name? ")
                student_data.append(student)
            except ValueError as e:
                IO.output_error_messages("That value is not the correct type of data!", e)
            except Exception as e:
                IO.output_error_messages("There was a non-specific error!", e)
            return student_data

        @staticmethod
        def output_error_messages(message: str, error: Exception = None):
            """
            Display error message
            """
            print(message)
            if error is not None:
                print("-- Technical Error Message -- ")
                print(error)


# Main Body
students = FileProcessor.read_data_from_file(file_name=FILE_NAME, student_data=students)

while True:
    IO.output_menu(menu=MENU)
    menu_choice = IO.input_menu_choice()
    if menu_choice == "1":
        IO.input_student_data(student_data=students)
        continue
    elif menu_choice == "2":
        IO.output_student_courses(student_data=students)
        continue
    elif menu_choice == "3":
        FileProcessor.write_data_to_file(file_name=FILE_NAME, student_data=students)
        continue
    elif menu_choice == "4":
        break