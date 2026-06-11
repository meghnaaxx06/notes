from django.urls import path
from . import views

urlpatterns = [
    path('home/',views.home, name='home'),
    path('register/',views.register_page,name='register_page'),
    path('',views.login_page,name='login_page'),
    path('delete/<int:id>/',views.delete_note,name='delete'),
    path('update/<int:id>/', views.update_note, name='update')
]