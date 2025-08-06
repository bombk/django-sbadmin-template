from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('blank/', views.blank, name='blank'),
    path('buttons/', views.buttons, name='buttons'),
    path('cards/', views.cards, name='cards'),
    path('charts/', views.charts, name='charts'),
    path('tables/', views.tables, name='tables'),
    path('utilities-color/', views.utilities_color, name='utilities_color'),
    path('utilities-border/', views.utilities_border, name='utilities_border'),
    path('utilities-animation/', views.utilities_animation, name='utilities_animation'),
    path('utilities-other/', views.utilities_other, name='utilities_other'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    path('forgot-password/', views.forgot_password, name='forgot_password'),
    path('404/', views.error_404, name='error_404'),
]

