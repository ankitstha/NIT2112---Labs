def calculate_grade(Mark):
    if Mark >=90:
        return "HD"
    elif Mark >=80:
        return "D"
    elif Mark >=70:
        return "C"
    elif Mark >=60:
        return "P"
    else:
        return "N"
def main():
    Mark = float(input("Enter the mark: "))
    Grade = calculate_grade(Mark)
    print("The grade is:", Grade)
main()
