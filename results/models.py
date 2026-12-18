from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=200)
    roll = models.CharField(max_length=50, unique=True)

    # Subjects: bangla, english, math, environment, bangla_hand, english_hand, bangla_oral, english_oral
    # Four semesters each. Drawing is a single fixed field.
    subjects = [
        'bangla', 'english', 'math', 'environment',
        'bangla_hand', 'english_hand', 'bangla_oral', 'english_oral'
    ]

    # Explicit semester fields for each subject (4 semesters)
    bangla_s1 = models.IntegerField(default=0)
    bangla_s2 = models.IntegerField(default=0)
    bangla_s3 = models.IntegerField(default=0)
    bangla_s4 = models.IntegerField(default=0)

    english_s1 = models.IntegerField(default=0)
    english_s2 = models.IntegerField(default=0)
    english_s3 = models.IntegerField(default=0)
    english_s4 = models.IntegerField(default=0)

    math_s1 = models.IntegerField(default=0)
    math_s2 = models.IntegerField(default=0)
    math_s3 = models.IntegerField(default=0)
    math_s4 = models.IntegerField(default=0)

    environment_s1 = models.IntegerField(default=0)
    environment_s2 = models.IntegerField(default=0)
    environment_s3 = models.IntegerField(default=0)
    environment_s4 = models.IntegerField(default=0)

    bangla_hand_s1 = models.IntegerField(default=0)
    bangla_hand_s2 = models.IntegerField(default=0)
    bangla_hand_s3 = models.IntegerField(default=0)
    bangla_hand_s4 = models.IntegerField(default=0)

    english_hand_s1 = models.IntegerField(default=0)
    english_hand_s2 = models.IntegerField(default=0)
    english_hand_s3 = models.IntegerField(default=0)
    english_hand_s4 = models.IntegerField(default=0)

    bangla_oral_s1 = models.IntegerField(default=0)
    bangla_oral_s2 = models.IntegerField(default=0)
    bangla_oral_s3 = models.IntegerField(default=0)
    bangla_oral_s4 = models.IntegerField(default=0)

    english_oral_s1 = models.IntegerField(default=0)
    english_oral_s2 = models.IntegerField(default=0)
    english_oral_s3 = models.IntegerField(default=0)
    english_oral_s4 = models.IntegerField(default=0)

    # Drawing: convert to 4 semester fields
    drawing_s1 = models.IntegerField(default=0)
    drawing_s2 = models.IntegerField(default=0)
    drawing_s3 = models.IntegerField(default=0)
    drawing_s4 = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.name} ({self.roll})"

    def sum_subject(self, subj):
        return sum(getattr(self, f'{subj}_s{i}') for i in range(1, 5))

    def avg_subject(self, subj):
        return self.sum_subject(subj) / 4.0

    def all_subjects(self):
        # include drawing as a subject
        return self.subjects + ['drawing']

    def total_of_avgs(self):
        return sum(self.avg_subject(s) for s in self.all_subjects())

