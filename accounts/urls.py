from django.urls import path
from .views import login_view, register_view, logout_view
from .views import secure_view
urlpatterns = [
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('logout/', logout_view, name='logout'),
    path('secure/', secure_view),
]
