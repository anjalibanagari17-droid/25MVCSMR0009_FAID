import csv
import json
import requests

CSV_FILE = "students.csv"
OUTPUT_FILE = "student_result.json"

SUBJECTS = ["math", "science", "english", "computer"]

API_URL = "https://jsonplaceholder.typicode.com/users/{}"


# Function to read CSV file

def read_students(filename):
    students = []

    with open(filename, "r", encoding="utf-8-sig") as file:
        reader = csv.reader(file)

        rows = [
            row for row in reader
            if row and any(value.strip() for value in row)
        ]

        headers = [h.strip().lower() for h in rows[0]]

        print("Detected columns:", headers)

        for row in rows[1:]:
            data = dict(zip(headers, row))

            student = {
                "id": int(data["id"]),
                "name": data["name"].strip()
            }

            marks = {}

            for subject in SUBJECTS:
                marks[subject] = int(data[subject])

            student["marks"] = marks
            students.append(student)

    return students



# Function to calculate total
def calculate_total(marks):
    return sum(marks.values())


# Function to calculate percentage
def calculate_percentage(total, max_marks):
    return round(total / max_marks * 100, 2)


# Function to assign grade
def assign_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


# Function to process students
def process_students(students):
    max_marks = len(SUBJECTS) * 100

    for s in students:
        s["total"] = calculate_total(s["marks"])
        s["percentage"] = calculate_percentage(
            s["total"], max_marks
        )
        s["grade"] = assign_grade(s["percentage"])
        s["result"] = "Fail" if s["grade"] == "F" else "Pass"

    return students


# Function to fetch API data
def fetch_api_data(student_id):
    try:
        response = requests.get(
            API_URL.format(student_id),
            timeout=5
        )

        response.raise_for_status()
        data = response.json()

        return {
            "email": data.get("email", "N/A"),
            "phone": data.get("phone", "N/A"),
            "city": data.get("address", {}).get("city", "N/A"),
            "company": data.get("company", {}).get("name", "N/A"),
            "data_source": "API"
        }

    except (requests.RequestException, ValueError):
        return {
            "email": "N/A",
            "phone": "N/A",
            "city": "N/A",
            "company": "N/A",
            "data_source": "API unavailable"
        }


# Function to combine student and API data
def combine_data(students):
    for s in students:
        s["extra_info"] = fetch_api_data(s["id"])

    return students


# Function to save JSON file
def save_json(data, filename):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


# Main function
def main():

    students = read_students(CSV_FILE)

    students = process_students(students)

    students = combine_data(students)

    save_json(students, OUTPUT_FILE)

    print("\nSTUDENT DETAILS")
    print("-" * 75)

    print(
        f"{'ID':<5}{'Name':<15}{'Total':<10}"
        f"{'Percentage':<13}{'Grade':<8}{'Result':<8}{'City'}"
    )

    print("-" * 75)

    for s in students:
        print(
            f"{s['id']:<5}"
            f"{s['name']:<15}"
            f"{s['total']:<10}"
            f"{s['percentage']:<13}"
            f"{s['grade']:<8}"
            f"{s['result']:<8}"
            f"{s['extra_info']['city']}"
        )

    if students:
        topper = max(students, key=lambda x: x["total"])

        print("\nTopper:", topper["name"])
        print("Highest Marks:", topper["total"], "/ 400")

    print("\nTotal Students:", len(students))
    print("JSON file saved successfully!")


if __name__ == "__main__":
    main()