import json
import datetime
import os

# Configuration
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, 'courses.json')
LOG_FILE = os.path.join(BASE_DIR, 'gpa_history.log')

def calculate_gp(marks):
    if marks >= 85: return 4.0
    elif marks >= 80: return 3.7
    elif marks >= 75: return 3.3
    elif marks >= 70: return 3.0
    elif marks >= 65: return 2.7
    elif marks >= 60: return 2.3
    elif marks >= 55: return 2.0
    elif marks >= 50: return 1.7
    else: return 0.0

def main():
    print(f"[{datetime.datetime.now()}] Starting GPA Calculation Job...")
    
    if not os.path.exists(DATA_FILE):
        print(f"Error: {DATA_FILE} not found.")
        return

    try:
        with open(DATA_FILE, 'r') as f:
            courses = json.load(f)
        
        total_points = 0
        total_credits = 0
        
        for course in courses:
            credit = course.get('credit', 0)
            marks = course.get('marks', 0)
            gp = calculate_gp(marks)
            
            total_points += gp * credit
            total_credits += credit
            print(f"Processed {course.get('name')}: {marks} marks -> {gp} GP")

        if total_credits > 0:
            gpa = total_points / total_credits
            result_line = f"{datetime.datetime.now().isoformat()} - Processed {len(courses)} courses - GPA: {gpa:.2f}\n"
        else:
            result_line = f"{datetime.datetime.now().isoformat()} - No valid credits found.\n"
        
        with open(LOG_FILE, 'a') as f:
            f.write(result_line)
            
        print(f"Job Complete. Result logged: {result_line.strip()}")

    except Exception as e:
        print(f"An error occurred: {e}")
        with open(LOG_FILE, 'a') as f:
            f.write(f"{datetime.datetime.now().isoformat()} - ERROR: {e}\n")

if __name__ == "__main__":
    main()
