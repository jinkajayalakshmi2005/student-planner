import datetime

print("STUDENT STUDY PLANNER ")

subjects = []
hours = []

n = int(input("Enter number of subjects: "))

for i in range(n):
    print("\nSubject", i+1)
    subject = input("Enter subject name: ")
    h = float(input("Total hours needed to study: "))
    
    subjects.append(subject)
    hours.append(h)

exam_date = input("\nEnter exam date (YYYY-MM-DD): ")

today = datetime.date.today()
exam = datetime.datetime.strptime(exam_date, "%Y-%m-%d").date()

days_left = (exam - today).days

if days_left <= 0:
    print("Exam date must be in the future!")
else:
    print("\nDays left for exam:", days_left)
    print("\nphysicsDAILY STUDY PLAN ")

    for i in range(n):
        daily_hours = hours[i] / days_left
        print(subjects[i], ":", round(daily_hours, 2), "hours per day")

print("\nGood luck with your studies!")