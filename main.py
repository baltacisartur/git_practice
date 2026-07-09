

class Student:
    def __init__(self, name: str, age: int, grades: list):
        self.name = name
        self.age = age
        self.grades = grades

    def __repr__(self):
        return f"Student: {self.name}, age: {self.age}, grades: {self.grades}"
    
    def add_grade(self, grade: int):
        notes = self.grades
        if not isinstance(grade, int):
            raise ValueError("grade should be only")
        if grade < 1 or grade > 10:
            raise ValueError("notes should be at 1-10")
        notes.append(grade)
        self.grades = notes
        print(f"[LOG] notes: {grade} been add for {self.name}")
        return self.grades
    
    def get_average_grade(self) -> None:
        if not self.grades:
            return None
        result = sum(self.grades) / len(self.grades)
        print([f"LOG average grade {self.name} : {result}"])
        return result

    def is_excellent(self) -> bool:
        if not self.grades:
            return f"{self.name} dont have any one notes"
        return self.get_average_grade() >= 4.5


persone_1 = Student("Alex", 25, [10, 10, 9])
print(persone_1.add_grade(9))
print(persone_1.get_average_grade())
print(persone_1.is_excellent())