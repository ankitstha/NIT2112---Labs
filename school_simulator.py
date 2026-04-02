class Student:
    def __init__(self, student_id, first_name, last_name):
        self.__student_id = student_id
        self._first_name = first_name
        self._last_name = last_name
        self.units_enrolled = []

    def get_full_name(self):
        return f"{self._first_name} {self._last_name}"
    
    def display_details(self):
        print(f"Student ID: {self.__student_id}")
        print(f"Name: {self.get_full_name()}")


if __name__ == "__main__":
    student1 = Student("0987", "NRG", "NA")
    student2 = Student("0654", "PRX", "APAC")

    print("--- Displaying Student Details ---")
    student1.display_details()
    student2.display_details()

    print(f"Full name: {student1.get_full_name()}")
    print(f"Units for {student2.get_full_name()}: {student2.units_enrolled}")
    print(student1._Student__student_id)

