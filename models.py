from sqlmodel import Field, Relationship, SQLModel

class University(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    city: str
    departments: list["Department"] = Relationship(back_populates="university")


class Department(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    university_id: int = Field(foreign_key="university.id")

    # Hər department yalnız bir university-yə aiddir.
    university: University | None = Relationship(back_populates="departments")


class StudentCourse(SQLModel, table=True):
    student_id: int | None = Field(
        default=None, foreign_key="student.id", primary_key=True
    )
    course_id: int | None = Field(
        default=None, foreign_key="course.id", primary_key=True
    )


class Student(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    full_name: str
    courses: list["Course"] = Relationship(
        back_populates="students", link_model=StudentCourse
    )


class Course(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str

    students: list[Student] = Relationship(
        back_populates="courses", link_model=StudentCourse
    )


class UniversityCreate(SQLModel):
    name: str
    city: str


class DepartmentCreate(SQLModel):
    name: str
    university_id: int


class StudentCreate(SQLModel):
    full_name: str


class CourseCreate(SQLModel):
    title: str
