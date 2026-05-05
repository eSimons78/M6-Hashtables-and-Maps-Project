import csv
from schedule_item import ScheduleItem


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