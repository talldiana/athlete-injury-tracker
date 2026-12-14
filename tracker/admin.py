from django.contrib import admin

from django.contrib import admin
from .models import Athlete, Injury, RehabPlan, Exercise, RehabExercise, TreatmentSession

admin.site.register(Athlete)
admin.site.register(Injury)
admin.site.register(RehabPlan)
admin.site.register(Exercise)
admin.site.register(RehabExercise)
admin.site.register(TreatmentSession)
