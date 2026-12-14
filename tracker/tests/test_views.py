import pytest
from django.urls import reverse
from tracker.models import Athlete, Injury, RehabPlan, TreatmentSession

@pytest.mark.django_db
class TestInjuryViews:

    def test_injury_create_post(self, client):
        athlete = Athlete.objects.create(
            name="Fake Athlete",
            age=25,
            sport="swimming",
            email="test@test.com"
        )
        response = client.post(reverse('injury_create', args=[athlete.id]), {
            'body_part': 'Knee',
            'injury_type': 'Sprain',
            'severity': 2,
            'date_occurred': '2026-01-01',
            'notes': 'Test notes'
        })
        assert response.status_code == 302
        assert Injury.objects.filter(injury_type='Sprain').exists()


@pytest.mark.django_db
class TestProgressView:

    def test_progress_page_loads(self, client):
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
        plan = RehabPlan.objects.create(injury=injury, status='in_progress')
        response = client.get(reverse('progress_view', args=[plan.id]))
        assert response.status_code == 200