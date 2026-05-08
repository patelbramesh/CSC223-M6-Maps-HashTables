# -----------------------------------------------------------
# Name: Bramesh Patel
# Date: May 8, 2026
# File: schedule.py
# Description:
# This file defines the Schedule class for the
# Course Schedule System project.
#
# The Schedule class:
# - Loads course data from a CSV file
# - Stores course objects in a dictionary
# - Searches using list comprehensions
# - Prints formatted schedule reports
# -----------------------------------------------------------

import csv

from schedule_item import ScheduleItem


class Schedule:
    """
    Manages all course schedule entries using
    a dictionary (hash table).
    """

    def __init__(self):
        """
        Creates an empty dictionary to store courses.
        """

        self.schedule_dict = {}

    def add_entry(self, item):
        """
        Adds a ScheduleItem object into the dictionary.
        """

        key = item.get_key()

        self.schedule_dict[key] = item

    def load_data(self, filename):
        """
        Loads course data from the CSV file.
        """

        try:

            # Open CSV file safely using utf-8-sig encoding
            with open(filename, encoding="utf-8-sig", newline="") as csv_file:

                # Read file rows as dictionaries
                reader = csv.DictReader(csv_file)

                # Process every row in the CSV file
                for row in reader:

                    # Create a ScheduleItem object
                    item = ScheduleItem(
                        subject=row["Subject"],
                        catalog=row["Catalog"],
                        section=row["Section"],
                        component=row["Component"],
                        session=row["Session"],
                        units=int(float(row["Units"])),
                        total_enrollment=int(float(row["TotEnrl"])),
                        capacity_enrollment=int(float(row["CapEnrl"])),
                        instructor=row["Instructor"]
                    )

                    # Add object to dictionary
                    self.add_entry(item)

            print("\nSchedule data loaded successfully.")

        except FileNotFoundError:
            print("\nError: CSV file not found.")

        except Exception as error:
            print(f"\nError loading file: {error}")

    def print_header(self):
        """
        Prints column headers.
        """

        print(
            f"{'Subject':<8}"
            f"{'Catalog':<10}"
            f"{'Section':<10}"
            f"{'Component':<12}"
            f"{'Session':<10}"
            f"{'Units':<8}"
            f"{'TotEnrl':<10}"
            f"{'CapEnrl':<10}"
            f"{'Instructor'}"
        )

        print("-" * 95)

    def print_schedule(self, items=None):
        """
        Prints all schedule entries.
        """

        # If no custom list is provided,
        # print all items in dictionary
        if items is None:
            items = self.schedule_dict.values()

        self.print_header()

        for item in items:
            item.print_item()

    def find_by_subject(self, subject):
        """
        Finds all classes matching a subject.
        Uses list comprehension.
        """

        return [
            item
            for item in self.schedule_dict.values()
            if item.subject.lower() == subject.lower()
        ]

    def find_by_subject_catalog(self, subject, catalog):
        """
        Finds classes matching subject and catalog number.
        Uses list comprehension.
        """

        return [
            item
            for item in self.schedule_dict.values()
            if item.subject.lower() == subject.lower()
            and item.catalog == catalog
        ]

    def find_by_instructor_last_name(self, last_name):
        """
        Finds classes by instructor last name.
        Uses list comprehension.
        """

        return [
            item
            for item in self.schedule_dict.values()
            if last_name.lower() in item.instructor.lower()
        ]