class Student:
    def __init__(self, name, student_id, email, age, department):
        self.name = name
        self.student_id = student_id
        self.__email = email          
        self.age = age
        self.department = department
        self.__marks = []             

   
    def get_email(self):
        return self.__email

    def set_email(self, email):
        if "@" in email:
            self.__email = email

    def get_marks(self):
        return self.__marks

    
    def add_marks(self, *marks):
        self.__marks.extend(marks)

    
    def display_info(self, show_email=False):
        print(f"Name: {self.name} ID: {self.student_id} Age: {self.age}  Dept: {self.department}")
        if show_email:
            print(f"Email: {self.__email}")
        print(f"Type: {self.get_student_type()}  Result: {self.calculate_result()}")

    def calculate_result(self):
        if not self.__marks:
            return "No marks"
        avg = sum(self.__marks) / len(self.__marks)
        return "Pass" if avg >= 40 else "Fail"

    def get_student_type(self):
        return "General Student"


class UndergraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, semester):
        super().__init__(name, student_id, email, age, department)
        self.semester = semester

    def get_student_type(self):
        return f"Undergraduate (Semester {self.semester})"


class GraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, research_topic):
        super().__init__(name, student_id, email, age, department)
        self.research_topic = research_topic

   
    def get_student_type(self):
        return f"Graduate (Research: {self.research_topic})"

   
    def calculate_result(self):
        marks = self.get_marks()
        if not marks:
            return "No marks"
        avg = sum(marks) / len(marks)
        return "Pass" if avg >= 50 else "Fail"


ug = UndergraduateStudent("Tousif", "150", "tousif@mail.com", 20, "CSE", 3)
gr = GraduateStudent("Rakib", "442", "rakib@mail.com", 25, "CSE", "Machine Learning")

ug.add_marks(45, 50, 42)     
gr.add_marks(45, 48)         


for s in [ug, gr]:
    s.display_info() 
    print("-" * 40)

ug.display_info(show_email=True)   


print(ug.get_email())
ug.set_email("new@mail.com")
print(ug.get_email())
