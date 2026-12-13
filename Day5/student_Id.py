
class Student:
    def __init__(self, name, roll_no, course, college):
        self.name = name
        self.roll_no = roll_no
        self.course = course
        self.college = college

    def display_id(self):
        print("\n" + "=" * 35)
        print("          STUDENT ID CARD")
        print("=" * 35)
        print("College :", self.college)
        print("-" * 35)
        print("Name    :", self.name)
        print("Roll No :", self.roll_no)
        print("Course  :", self.course)
        print("=" * 35)
        print("       VALID STUDENT ID")
        print("=" * 35)

s1 = Student(
    "Virat Kohli",
    "18",
    "ECE",
    "JAIN COLLEGE"
)

s1.display_id()

