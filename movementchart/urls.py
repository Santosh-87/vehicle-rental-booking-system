from django.urls import path
from . import views

urlpatterns = [
    path('', views.movement_chart, name='movement_chart_today'),
    path('chart/<str:chart_date>/', views.movement_chart, name='movement_chart'),
    path('chart/<str:chart_date>/add/', views.add_booking, name='add_booking'),
    path('chart/<str:chart_date>/process-next/', views.process_next, name='process_next'),
    path('chart/<str:chart_date>/process-priority/', views.process_next_priority, name='process_next_priority'),
    path('chart/<str:chart_date>/undo/', views.undo_last, name='undo_last'),
    path('chart/<str:chart_date>/update-priority/', views.update_priority, name='update_priority'),
    path('all/', views.all_bookings, name='all_bookings'),
    path('goto/', views.goto_date, name='goto_date'),
]
