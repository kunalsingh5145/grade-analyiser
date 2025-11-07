# ========================================
# GradeBook Analyzer
# Course: Programming for Problem Solving using Python
# Name: Ashish kumar
# Date: November 5, 2025
# ========================================

def calculate_average(marks_dict):
    """Calculate the average marks of all students"""
    total = sum(marks_dict.values())
    count = len(marks_dict)
    return total / count if count > 0 else 0

def calculate_median(marks_dict):
    """Calculate the median marks"""
    marks_list = sorted(marks_dict.values())
    n = len(marks_list)
    if n == 0:
        return 0
    if n % 2 == 0:
        # If even number of students, average of middle two
        return (marks_list[n//2 - 1] + marks_list[n//2]) / 2
    else:
        # If odd number of students, middle value
        return marks_list[n//2]

def find_max_score(marks_dict):
    """Find the highest score"""
    return max(marks_dict.values()) if marks_dict else 0

def find_min_score(marks_dict):
    """Find the lowest score"""
    return min(marks_dict.values()) if marks_dict else 0

def assign_grade(marks):
    """Assign letter grade based on marks"""
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"

def display_statistics(marks_dict):
    """Display all statistical analysis"""
    print("\n" + "="*50)
    print("STATISTICAL ANALYSIS")
    print("="*50)
    print(f"Average Marks: {calculate_average(marks_dict):.2f}")
    print(f"Median Marks: {calculate_median(marks_dict):.2f}")
    print(f"Highest Score: {find_max_score(marks_dict)}")
    print(f"Lowest Score: {find_min_score(marks_dict)}")
    print("="*50)

def display_grade_distribution(grades_dict):
    """Count and display grade distribution"""
    grade_count = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
    
    for grade in grades_dict.values():
        grade_count[grade] += 1
    
    print("\n" + "="*50)
    print("GRADE DISTRIBUTION")
    print("="*50)
    for grade in ["A", "B", "C", "D", "F"]:
        print(f"Grade {grade}: {grade_count[grade]} student(s)")
    print("="*50)

def display_results_table(marks_dict, grades_dict):
    """Display formatted results table"""
    print("\n" + "="*50)
    print("STUDENT RESULTS")
    print("="*50)
    print(f"{'Name':<20} {'Marks':<10} {'Grade':<10}")
    print("-" * 50)
    
    for name, marks in marks_dict.items():
        grade = grades_dict[name]
        print(f"{name:<20} {marks:<10} {grade:<10}")
    
    print("="*50)

def main():
    """Main function to run the GradeBook Analyzer"""
    
    # Welcome message
    print("\n" + "="*50)
    print("WELCOME TO GRADEBOOK ANALYZER")
    print("="*50)
    print("Analyze student grades quickly and easily!")
    print("="*50 + "\n")
    
    while True:
        # Task 2: Data Entry (Manual Input)
        marks = {}
        
        try:
            num_students = int(input("How many students are in the class? "))
            
            if num_students <= 0:
                print("Please enter a positive number of students.")
                continue
            
            print("\nEnter student details:")
            print("-" * 50)
            
            for i in range(num_students):
                name = input(f"Enter name of student {i+1}: ").strip()
                while True:
                    try:
                        marks_input = float(input(f"Enter marks for {name} (0-100): "))
                        if 0 <= marks_input <= 100:
                            marks[name] = marks_input
                            break
                        else:
                            print("Marks must be between 0 and 100. Try again.")
                    except ValueError:
                        print("Invalid input! Please enter a number.")
            
            # Task 3: Statistical Analysis
            display_statistics(marks)
            
            # Task 4: Grade Assignment
            grades = {}
            for name, mark in marks.items():
                grades[name] = assign_grade(mark)
            
            display_grade_distribution(grades)
            
            # Task 5: Pass/Fail Filter (using list comprehension)
            passed_students = [name for name, m in marks.items() if m >= 40]
            failed_students = [name for name, m in marks.items() if m < 40]
            
            print("\n" + "="*50)
            print("PASS/FAIL SUMMARY")
            print("="*50)
            print(f"Passed Students ({len(passed_students)}): {', '.join(passed_students) if passed_students else 'None'}")
            print(f"Failed Students ({len(failed_students)}): {', '.join(failed_students) if failed_students else 'None'}")
            print("="*50)
            
            # Task 6: Results Table
            display_results_table(marks, grades)
            
            # Ask user to continue or exit
            print("\n" + "="*50)
            choice = input("Do you want to analyze another class? (yes/no): ").strip().lower()
            if choice != "yes" and choice != "y":
                print("\nThank you for using GradeBook Analyzer!")
                print("Happy coding and stay curious!")
                print("="*50)
                break
        
        except ValueError:
            print("\nInvalid input! Please enter a valid number.")
        except Exception as e:
            print(f"\nAn error occurred: {e}")
            print("Please try again.")

# Run the program
if __name__ == "__main__":
    main()
