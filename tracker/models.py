from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator #for pain score

# Creating six domain models: athelete, injury, rehabplan, exercise, rehabexercise, treatmentsession

# 1 Athlete - id (pk), name, age, sport, email, date_registred:
class Athlete(models.Model):
#Django automatically adds an id field as primary key
    name = models.CharField(max_length= 100) #text field with a max length
    age = models.IntegerField()
    sport = models.CharField(max_length= 100)
    email = models.EmailField()
    date_registered = models.DateField(auto_now_add=True)  # auto-sets to today on creation https://www.geeksforgeeks.org/python/difference-between-autonowadd-and-autonow-in-django/

    def __str__(self):
        return self.name

# 2 Injury - integer (pk), athlete, body_part, injury_type, severity, date_occurred, notes
class Injury(models.Model):
    SEVERITY_CHOICES = [
        (1, 'Grade 1 - Minor'),
        (2, 'Grade 2 - Moderate'),
        (3, 'Grade 3 - Serious'),
        (4, 'Grade 4 - Severe'),
        (5, 'Grade 5 - Critical'),
    ]
    athlete =  models.ForeignKey(Athlete, on_delete=models.CASCADE) #on_delete means if i delete athelte, all the injuries get deleted too.
    body_part = models.CharField(max_length=50)
    injury_type = models.CharField(max_length = 50) #im thinking here torsion, sprain, strain, concussion, fracture etc.
    severity = models.IntegerField(choices=SEVERITY_CHOICES) #grades upto 5 (minor-moderate-serious-severe-critical)
    date_occurred = models.DateField()
    notes = models.TextField(max_length=800)

    def __str__(self):
        return f"{self.injury_type} - {self.body_part}"  #"Sprain - Knee"

# 3 RehabPlan - id (pk), injury, start_date, status
class RehabPlan(models.Model):
    STATUS_CHOICES = [
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('paused', 'Paused'),
        ('stopped', 'Stopped'),
    ]
    injury = models.ForeignKey(Injury, on_delete = models.CASCADE)
    start_date = models.DateField(auto_now_add = True)
    status= models.CharField(max_length=20, choices=STATUS_CHOICES, default='in_progress') #what should status be? just inprogress or finished or stopped or paused?

    def __str__(self):
        return f"{self.injury.athlete.name} - {self.injury} - {self.status}"

# 4 Exercise - integer (pk), name, description, body_part, wger_id
class Exercise(models.Model):
    name = models.CharField(max_length = 100)
    description = models.TextField()
    body_part = models.CharField(max_length = 50)
    wger_id = models.IntegerField(unique=True, null=True)  # null=True avoids migration default issues

    def __str__(self):
        return self.name

# 5 RehabExercise - integer (pk), plan, exercise, sets, reps, frequency_per_weel, date_assigned
class RehabExercise(models.Model):
    plan = models.ForeignKey(RehabPlan, on_delete=models.CASCADE)
    exercise = models.ForeignKey(Exercise, on_delete=models.CASCADE)
    sets = models.IntegerField()
    reps = models.IntegerField()
    frequency_per_week = models.IntegerField()
    date_assigned = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.exercise.name} - {self.plan}"

# 6 TreatmentSession - integer (pk), plan, session_date, pain_score, duration_minutes, notes
class TreatmentSession(models.Model):
    plan = models.ForeignKey(RehabPlan, on_delete = models.CASCADE)
    session_date = models.DateField(auto_now_add=True)
    pain_score = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(10)])
    duration_minutes = models.IntegerField()
    notes = models.TextField()

    def __str__(self):
        return f"{self.plan} - {self.session_date}"

