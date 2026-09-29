from django.db import models


class AcademicSession(models.Model):
    college = models.ForeignKey(
        "organizations.College",
        on_delete=models.CASCADE,
        related_name="academic_sessions",
    )
    name = models.CharField(max_length=20)
    start_date = models.DateField()
    end_date = models.DateField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["college", "name"],
                name="unique_session_per_college",
            )
        ]

    def __str__(self):
        return f"{self.college.code} - {self.name}"


class Course(models.Model):
    department = models.ForeignKey(
        "organizations.Department",
        on_delete=models.CASCADE,
        related_name="courses",
    )
    name = models.CharField(max_length=150)
    code = models.CharField(max_length=50)
    duration_years = models.PositiveSmallIntegerField(default=4)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["department", "code"],
                name="unique_course_code_per_department",
            )
        ]

    def __str__(self):
        return f"{self.code} - {self.name}"


class ClassSection(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="class_sections",
    )
    academic_session = models.ForeignKey(
        AcademicSession,
        on_delete=models.CASCADE,
        related_name="class_sections",
    )
    name = models.CharField(max_length=50)
    year_number = models.PositiveSmallIntegerField()
    semester_number = models.PositiveSmallIntegerField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["course", "academic_session", "name"],
                name="unique_class_section_per_session",
            )
        ]

    def __str__(self):
        return f"{self.course.code} - {self.name} - {self.academic_session.name}"


class Room(models.Model):
    college = models.ForeignKey(
        "organizations.College",
        on_delete=models.CASCADE,
        related_name="rooms",
    )
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=50)
    capacity = models.PositiveIntegerField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["college", "code"],
                name="unique_room_code_per_college",
            )
        ]

    def __str__(self):
        return f"{self.college.code} - {self.code}"

class Subject(models.Model):
    department = models.ForeignKey(
        "organizations.Department",
        on_delete=models.CASCADE,
        related_name="subjects",
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="subjects",
        null=True,
        blank=True,
    )
    name = models.CharField(max_length=150)
    code = models.CharField(max_length=50)
    credits = models.PositiveSmallIntegerField(default=3)
    semester_number = models.PositiveSmallIntegerField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["department", "code"],
                name="unique_subject_code_per_department",
            )
        ]

    def __str__(self):
        return f"{self.code} - {self.name}"

class StudentEnrollment(models.Model):
    student = models.ForeignKey(
        "admissions.StudentProfile",
        on_delete=models.CASCADE,
        related_name="enrollments",
    )
    class_section = models.ForeignKey(
        ClassSection,
        on_delete=models.CASCADE,
        related_name="student_enrollments",
    )
    academic_session = models.ForeignKey(
        AcademicSession,
        on_delete=models.CASCADE,
        related_name="student_enrollments",
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["student", "academic_session"],
                name="unique_student_enrollment_per_session",
            )
        ]

    def __str__(self):
        return f"{self.student} - {self.class_section}"


class TeacherSubjectAssignment(models.Model):
    teacher = models.ForeignKey(
        "admissions.TeacherProfile",
        on_delete=models.CASCADE,
        related_name="subject_assignments",
    )
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="teacher_assignments",
    )
    class_section = models.ForeignKey(
        ClassSection,
        on_delete=models.CASCADE,
        related_name="teacher_assignments",
    )
    academic_session = models.ForeignKey(
        AcademicSession,
        on_delete=models.CASCADE,
        related_name="teacher_assignments",
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=[
                    "teacher",
                    "subject",
                    "class_section",
                    "academic_session",
                ],
                name="unique_teacher_subject_class_assignment",
            )
        ]

    def __str__(self):
        return f"{self.teacher} - {self.subject} - {self.class_section}"
