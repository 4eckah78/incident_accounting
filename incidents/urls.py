from django.urls import path
from . import views

urlpatterns = [
    path('incidents/', views.CreateIncidentView.as_view(), name='create_incident'),
    path('incidents/list/', views.ListIncidentsView.as_view(), name='list_incidents'),
    path('incidents/<int:incident_id>/status/', views.UpdateIncidentStatusView.as_view(), name='update_incident_status'),
]