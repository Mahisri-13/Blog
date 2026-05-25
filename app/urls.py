from django.urls import path
from . import views

urlpatterns = [

    path('', views.home),

    path('post/<int:id>/', views.detail),

    path('delete/<int:id>/', views.delete_post),

    path('login/', views.login_view),

    path('logout/', views.logout_view),

    path('register/', views.register_view),
]