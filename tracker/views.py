from django.shortcuts import render, redirect
from .models import Athlete, Injury, RehabPlan, Exercise, RehabExercise, TreatmentSession
from .wger_service import save_exercises_to_db
import json

# should show athletes on home page
def athlete_list(request):
    athletes = Athlete.objects.all()
    injuries = Injury.objects.all()
    return render(request, 'tracker/athlete_list.html', {
        'athletes': athletes,
        'injuries': injuries,
    })

#creating a new athlete

def athlete_create(request):
    if request.method == 'POST': #form
        name = request.POST.get('name')
        age = request.POST.get('age')
        sport = request.POST.get('sport')
        email = request.POST.get('email')

        athlete = Athlete(
            name=name,
            age=age,
            sport=sport,
            email=email
        )
        athlete.save()
        return redirect('athlete_list')

    return render(request, 'tracker/athlete_create.html')

# creating a new injury
def injury_create(request, athlete_id):
    athlete = Athlete.objects.get(id=athlete_id)

    if request.method == 'POST':
        Injury.objects.create(
            athlete=athlete,
            body_part=request.POST.get('body_part'),
            injury_type=request.POST.get('injury_type'),
            severity=request.POST.get('severity'),
            date_occurred=request.POST.get('date_occurred'),
            notes=request.POST.get('notes'),
        )
        return redirect('athlete_list')

    return render(
        request,
        'tracker/injury_create.html', {'athlete': athlete})

# should create a plan linked to injury
def rehabplan_create(request, injury_id):
    injury = Injury.objects.get(id=injury_id)

    if request.method == 'POST':
        plan = RehabPlan.objects.create(
            injury=injury,
            status='in_progress'
        )
        save_exercises_to_db(injury.body_part)
        return redirect('rehabplan_detail', plan_id=plan.id)

    return render(
        request,
        'tracker/rehabplan_create.html', {'injury': injury})

#shows the rehab plan
def rehabplan_detail(request, plan_id):
    plan = RehabPlan.objects.get(id=plan_id)
    exercises = Exercise.objects.all()

    if request.method == 'POST':
        exercise_id = request.POST.get('exercise_id')
        exercise = Exercise.objects.get(id=exercise_id)
        RehabExercise.objects.create(
            plan=plan,
            exercise=exercise,
            sets=request.POST.get('sets'),
            reps=request.POST.get('reps'),
            frequency_per_week=request.POST.get('frequency_per_week'),
        )
        return redirect('rehabplan_detail', plan_id=plan.id)

    rehab_exercises = RehabExercise.objects.filter(plan=plan)
    return render(request, 'tracker/rehabplan_detail.html', {
        'plan': plan,
        'exercises': exercises,
        'rehab_exercises': rehab_exercises,
    })

#treatment session log feature
def session_create(request, plan_id):
    plan = RehabPlan.objects.get(id=plan_id)

    if request.method == 'POST':
        TreatmentSession.objects.create(
            plan=plan,
            pain_score=request.POST.get('pain_score'),
            duration_minutes=request.POST.get('duration_minutes'),
            notes=request.POST.get('notes'),
        )
        return redirect('rehabplan_detail', plan_id=plan.id)

    return render(
        request,
        'tracker/session_create.html', {'plan': plan})

#dashboard
def dashboard(request):
    # getting all active rehab plans
    active_plans = RehabPlan.objects.filter(status='in_progress')

    dashboard_data = []
    for plan in active_plans:
        # get the latest session for this plan
        latest_session = TreatmentSession.objects.filter(plan=plan).order_by('-session_date').first()

        dashboard_data.append({
            'plan': plan,
            'athlete': plan.injury.athlete,
            'injury': plan.injury,
            'latest_session': latest_session,
            'ready_to_return': latest_session and latest_session.pain_score == 0,
        })

    return render(
        request,
        'tracker/dashboard.html', {'dashboard_data': dashboard_data})

#should show trend of pain score in time
def progress_view(request, plan_id):
    plan = RehabPlan.objects.get(id=plan_id)
    sessions = TreatmentSession.objects.filter(plan=plan).order_by('session_date')

    # prepare data for the chart
    dates = [str(s.session_date) for s in sessions]
    pain_scores = [s.pain_score for s in sessions]

    return render(request, 'tracker/progress.html', {
        'plan': plan,
        'sessions': sessions,
        'dates_json': json.dumps(dates),
        'pain_scores_json': json.dumps(pain_scores),
    })