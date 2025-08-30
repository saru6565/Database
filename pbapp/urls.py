from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('pesticides/', views.pesticides, name='pesticides'),
    path('search/', views.search_results, name='search_results'),

    path('microorganisms/', views.microOrganisms, name="microorganisms"),
    path('submit_work/', views.submitWork, name="submitwork"),

]

#NEW PATH HERE
path('create-project/', views.createProject, name="create-project")
