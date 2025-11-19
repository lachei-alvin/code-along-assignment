ALL_COURSES = [
    "Data Science",
    "Software Engineering",
    "DevOPS",
    "Cyber Security",
    "AI Engineering",
    "High School Bootcamp",
    "Product Design",
    "Data Analytics",
    "Data Analytics for HR Professionals",
]

ALLOWED_GENDERS = ["male", "female", "other"]


class Student:
    student_count = 0
    all_students = []

    def __init__(
        self, first_name, last_name, age, gender, student_id, course, instructor
    ):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.gender = gender
        self.student_id = student_id
        self.course = course
        self.instructor = instructor
        Student.student_count += 1
        Student.all_students.append(self)

    # --- First Name ---
    @property
    def first_name(self):
        return self._first_name

    @first_name.setter
    def first_name(self, value):
        if not value.strip():
            raise ValueError("First name cannot be empty")
        self._first_name = value

    # --- Last Name ---
    @property
    def last_name(self):
        return self._last_name

    @last_name.setter
    def last_name(self, value):
        if not value.strip():
            raise ValueError("Last name cannot be empty")
        self._last_name = value

    # --- Age ---
    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 18:
            raise ValueError("Age must be above 18")
        self._age = value

    # --- Gender ---
    @property
    def gender(self):
        return self._gender

    @gender.setter
    def gender(self, value):
        if value.lower() not in ALLOWED_GENDERS:
            raise ValueError(f"Gender must be one of {ALLOWED_GENDERS}")
        self._gender = value.lower()

    # --- Course ---
    @property
    def course(self):
        return self._course

    @course.setter
    def course(self, course):
        if course not in ALL_COURSES:
            raise ValueError("The course is not offered")
        self._course = course

    # --- Fullname ---
    @property
    def fullname(self):
        return f"{self.first_name} {self.last_name}"

    # --- Email ---
    @property
    def email(self):
        return f"{self.first_name.lower()}.{self.last_name.lower()}@student.moringaschool.com"

    # --- Class methods ---
    @classmethod
    def total_students(cls):
        return f"The total number of students is: {cls.student_count}"

    @classmethod
    def student_list(cls):
        return [student.fullname for student in cls.all_students]

    # --- Static methods ---
    @staticmethod
    def reverse_name(first_name, last_name):
        return f"{last_name} {first_name}"
