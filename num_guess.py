#!/usr/bin/env python3

# Created by: Angelo Garcia
# Created on: September 30th, 2025
# This program checks if there are over 30 students

# Define constants here, using all caps
MAX_STUDENTS = 30


def main():
    # get number of students
    number_of_students = int(input("Enter the number of students: "))
    print("")

    # check if there are too many students
    if number_of_students > MAX_STUDENTS:
        print("There are too many students!")
    else:
        print("There is a normal number of students.")


if __name__ == "__main__":
    main()
