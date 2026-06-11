from django.db import models

# Create your models here.


class School(models.Model):
    name = models.CharField(max_length=255)
    short_name = models.CharField(max_length=50)
    address = models.TextField()

    def __str__(self):
        return self.name


class Classroom(models.Model):
    school = models.ForeignKey(
        School,
        on_delete=models.CASCADE,
        related_name="classrooms"
    )

    grade = models.IntegerField()
    room = models.IntegerField()

    def __str__(self):
        return f"{self.grade}/{self.room}"


class Teacher(models.Model):
    GENDER_CHOICES = (
        ("M", "Male"),
        ("F", "Female")
    )

    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)

    classrooms = models.ManyToManyField(
        Classroom,
        related_name="teachers"
    )

    def __str__(self):
        return f"{self.firstname} {self.lastname}"


class Student(models.Model):
    GENDER_CHOICES = (
        ("M", "Male"),
        ("F", "Female")
    )

    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)

    classroom = models.ForeignKey(
        Classroom,
        on_delete=models.CASCADE,
        related_name="students"
    )

    def __str__(self):
        return f"{self.firstname} {self.lastname}"