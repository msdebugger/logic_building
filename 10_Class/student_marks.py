class Student:
    def __init__(self, name: str, roll_no: int, marks: list[int]):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def total(self):
        return sum(self.marks)

    def average(self):
        return sum(self.marks) / len(self.marks)

    def grade(self):
        avg = self.average()

        if avg >= 90:
            print("A")

        elif avg >= 60 and avg < 90:
            print("B")

        else:
            print("C")


student1 = Student("Varsha", 12, [12, 30, 25])

total = student1.total()
print(total)

average = student1.average()
print(average)

student1.grade()