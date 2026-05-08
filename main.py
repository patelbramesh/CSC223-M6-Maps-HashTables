# -----------------------------------------------------------
# Name: Bramesh Patel
# Date: May 8, 2026
# File: main.py
# Description:
# This file runs the Course Schedule System.
#
# The program:
# - Loads course data from a CSV file
# - Displays a user menu
# - Allows searching/filtering of courses
# - Prints formatted reports
# -----------------------------------------------------------

from schedule import Schedule


def display_menu():
    """
    Displays the main menu options.
    """

    print("\n========== Course Schedule System ==========")
    print("1. Display Full Schedule")
    print("2. Search by Subject")
    print("3. Search by Subject and Catalog")
    print("4. Search by Instructor Last Name")
    print("5. Quit")
    print("============================================")


def main():
    """
    Main program function.
    """

    # Create Schedule object
    schedule = Schedule()

    # CSV filename
    filename = "STEM - Summer 2022 Schedule of Classes as of 05-02-22.csv"

    # Load course data
    schedule.load_data(filename)

    # Menu loop
    while True:

        display_menu()

        choice = input("\nEnter your choice: ")

        # Display full schedule
        if choice == "1":

            print("\n----- FULL SCHEDULE -----\n")

            schedule.print_schedule()

        # Search by subject
        elif choice == "2":

            subject = input("\nEnter subject (example: BIO): ")

            results = schedule.find_by_subject(subject)

            if results:

                print(f"\nCourses found for subject: {subject}\n")

                schedule.print_schedule(results)

            else:
                print("\nNo matching courses found.")

        # Search by subject and catalog
        elif choice == "3":

            subject = input("\nEnter subject: ")

            catalog = input("Enter catalog number: ")

            results = schedule.find_by_subject_catalog(
                subject,
                catalog
            )

            if results:

                print(
                    f"\nCourses found for "
                    f"{subject} {catalog}\n"
                )

                schedule.print_schedule(results)

            else:
                print("\nNo matching courses found.")

        # Search by instructor
        elif choice == "4":

            last_name = input(
                "\nEnter instructor last name: "
            )

            results = schedule.find_by_instructor_last_name(
                last_name
            )

            if results:

                print(
                    f"\nCourses found for instructor: "
                    f"{last_name}\n"
                )

                schedule.print_schedule(results)

            else:
                print("\nNo matching courses found.")

        # Quit program
        elif choice == "5":

            print("\nExiting program... Goodbye!")

            break

        # Invalid menu choice
        else:

            print("\nInvalid choice. Please try again.")


# Run the program
main()