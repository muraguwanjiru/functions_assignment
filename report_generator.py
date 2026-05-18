name = input("Enter student name: ")
backend = int(input("Enter Backend marks: "))
frontend = int(input("Enter Frontend marks: "))
design = int(input("Enter Design marks: "))

def calculate_average(backend, frontend, design):
    average=(backend + frontend + design) // 3
    return average

def grade_student(average):
    if average >= 80:
        return 'A'
    elif average >= 70:
        return 'B'
    elif average >= 60:
        return 'C'
    elif average >= 50:
        return 'D'
    else:
        return 'E'

def create_report(name, backend, frontend, design):
    average=calculate_average(backend, frontend, design)
    grade = grade_student(average)
    
    return {
        'name': name,
        'Backend': backend,
        'Frontend': frontend,
        'Design': design,
        'average': average,
        'grade': grade
    }
print(create_report(name, backend, frontend, design))