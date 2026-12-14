import pytest
from tracker.models import Athlete, Injury, RehabPlan, Exercise, RehabExercise, TreatmentSession


@pytest.mark.django_db
class TestAthleteModel:

    def test_athlete_creation(self):
        athlete = Athlete.objects.create(
            name="Fake Athlete",
            age=25,
            sport="swimming",
            email="test@test.com"
        )
        assert athlete.name == "Fake Athlete"
        assert athlete.age == 25
        assert athlete.sport == "swimming"

    def test_athlete_str(self):
        athlete = Athlete.objects.create(
            name="Diana",
            age=22,
            sport="Skiing",
            email="diana@test.com"
        )
        assert str(athlete) == "Diana"


@pytest.mark.django_db
class TestInjuryModel:

    def test_injury_creation(self):
        athlete = Athlete.objects.create(
            name="Fake Athlete",
            age=25,
            sport="swimming",
            email="test@test.com"
        )
        injury = Injury.objects.create(
            athlete=athlete,
            body_part="Knee",
            injury_type="Sprain",
            severity=2,
            date_occurred="2026-01-01",
            notes="Test notes"
        )
        assert injury.athlete == athlete
        assert injury.body_part == "Knee"
        assert injury.severity == 2

    def test_injury_str(self):
        athlete = Athlete.objects.create(
            name="Fake Athlete",
            age=25,
            sport="swimming",
            email="test@test.com"
        )
        injury = Injury.objects.create(
            athlete=athlete,
            body_part="Knee",
            injury_type="Sprain",
            severity=2,
            date_occurred="2026-01-01",
            notes="Test notes"
        )
        assert str(injury) == "Sprain - Knee"


@pytest.mark.django_db
class TestRehabPlanModel:

    def test_rehabplan_creation(self):
        athlete = Athlete.objects.create(
            name="Fake Athlete",
            age=25,
            sport="swimming",
            email="test@test.com"
        )
        injury = Injury.objects.create(
            athlete=athlete,
            body_part="Knee",
            injury_type="Sprain",
            severity=2,
            date_occurred="2026-01-01",
            notes="Test notes"
        )
        plan = RehabPlan.objects.create(
            injury=injury,
            status='in_progress'
        )
        assert plan.injury == injury
        assert plan.status == 'in_progress'