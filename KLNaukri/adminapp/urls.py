from django.urls import path
from . import views
urlpatterns = [
    path('',views.adminapphomepage,name='adminapphomepage'),
    path('printer/',views.printer,name='printer'),
    path('timetable/',views.timetable,name='timetable'),
    path('time1/',views.time1,name='time1'),
    path('weather1/',views.weather1,name='weather1'),

]

