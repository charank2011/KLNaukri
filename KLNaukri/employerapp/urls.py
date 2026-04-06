from django.urls import path
from . import views
urlpatterns = [
    path('employerhomepage/',views.employerapphomepage,name='employerapphomepage'),
    path('crudfunction/',views.crudfunction,name='crudfunction'),
    path('crud_insert/',views.crud_insert,name='crud_insert'),

]