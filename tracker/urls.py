
from django.urls import path
from . import views

urlpatterns = [
    path('', views.athlete_list, name='athlete_list'),
    path('athletes/create/', views.athlete_create, name='athlete_create'),
    path('athletes/<int:athlete_id>/injury/create/', views.injury_create, name='injury_create'),
    path('injury/<int:injury_id>/rehabplan/create/', views.rehabplan_create, name='rehabplan_create'),
    path('rehabplan/<int:plan_id>/', views.rehabplan_detail, name='rehabplan_detail'),
    path('rehabplan/<int:plan_id>/session/create/', views.session_create, name='session_create'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('rehabplan/<int:plan_id>/progress/', views.progress_view, name='progress_view'),
]