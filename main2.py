import csv
from dataclasses import dataclass


@dataclass
class ScheduleItem:
    subject: str
    catalog: str
    section: str
    component: str
    session: str
    units: int
    total_enrolled: int
    capacity_enrolled: int
    instructor: str

    def get_key(self):
        return f"{self.subject}_{self.catalog}_{self.section}"

    def print(self):
        print(
            f"{self.subject:<8}"
            f"{self.catalog:<9}"
            f"{self.section:<9}"
            f"{self.component:<11}"
            f"{self.session:<9}"
            f"{self.units:<8}"
            f"{self.total_enrolled:<10}"
            f"{self.capacity_enrolled:<10}"
            f"{self.instructor}"
        )


class Schedule:
    def __init__(self):
        self.schedule_items = {}

    def add_entry(self, item):
        key = item.get_key()
        self.schedule_items[key] = item

    def load_from_csv(self, filename):
        try:
            with open(filename, encoding="utf-8-sig", newline="") as csvfile:
                reader = csv.DictReader(csvfile)

                for row in reader:
                    item = ScheduleItem(
                        subject=row["Subject"],
                        catalog=row["Catalog"],
                        section=row["Section"],
                        component=row["Component"],
                        session=row["Session"],
                        units=int(row["Units"]),
                        total_enrolled=int(row["TotEnrl"]),
                        capacity_enrolled=int(row["CapEnrl"]),
                        instructor=row["Instructor"]
                    )

                    self.add_entry(item)

        except FileNotFoundError:
            print(f"Error: The file '{filename}' was not found.")

        except KeyError as error:
            print(f"Error: Missing column in CSV file: {error}")

        except ValueError:
            print("Error: Could not convert one of the number fields to an integer.")

    def print_header(self):
        print(
            f"{'Subject':<8}"
            f"{'Catalog':<9}"
            f"{'Section':<9}"
            f"{'Component':<11}"
            f"{'Session':<9}"
            f"{'Units':<8}"
            f"{'TotEnrl':<10}"
            f"{'CapEnrl':<10}"
            f"Instructor"
        )
        print("-" * 90)

    def print(self):
        self.print_header()

        for item in self.schedule_items.values():
            item.print()

    def print_results(self, results):
        if len(results) == 0:
            print("No matching courses found.")
            return

        self.print_header()

        for item in results:
            item.print()

    def find_by_subject(self, subject):
        subject = subject.upper()

        return [
            item for item in self.schedule_items.values()
            if item.subject.upper() == subject
        ]

    def find_by_subject_catalog(self, subject, catalog):
        subject = subject.upper()

        return [
            item for item in self.schedule_items.values()
            if item.subject.upper() == subject and item.catalog == catalog
        ]

    def find_by_instructor_last_name(self, last_name):
        last_name = last_name.lower()

        return [
            item for item in self.schedule_items.values()
            if item.instructor.lower().startswith(last_name)
        ]


def display_menu():
    print()
    print("Course Schedule System")
    print("1. Display all courses")
    print("2. Search by subject")
    print("3. Search by subject and catalog number")
    print("4. Search by instructor last name")
    print("5. Quit")
    print()


def main():
    filename = "STEM - Summer 2022 Schedule of Classes as of 05-02-22.csv"

    schedule = Schedule()
    schedule.load_from_csv(filename)

    while True:
        display_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            schedule.print()

        elif choice == "2":
            subject = input("Enter subject, such as BIO or ITP: ")
            results = schedule.find_by_subject(subject)
            schedule.print_results(results)

        elif choice == "3":
            subject = input("Enter subject, such as BIO or ITP: ")
            catalog = input("Enter catalog number, such as 141 or 220: ")
            results = schedule.find_by_subject_catalog(subject, catalog)
            schedule.print_results(results)

        elif choice == "4":
            last_name = input("Enter instructor last name: ")
            results = schedule.find_by_instructor_last_name(last_name)
            schedule.print_results(results)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()