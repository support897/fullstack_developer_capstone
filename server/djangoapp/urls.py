from django.urls import path
from . import views
app_name = "djangoapp"
urlpatterns = [
    path("", views.index, name="index"),
    path("login/", views.login_page, name="login_page"),
    path("logout/", views.logout_page, name="logout_page"),
    path("dealer/<int:dealer_id>", views.dealer_detail, name="dealer_detail"),
    path("postreview/<int:dealer_id>", views.add_review, name="add_review"),
    path("api/login", views.login_user, name="login"),
    path("api/logout", views.logout_user, name="logout"),
    path("api/register", views.register_user, name="register"),
    path("api/get_dealers", views.get_dealers, name="get_dealers"),
    path("api/get_dealer/<int:dealer_id>", views.get_dealer_by_id, name="get_dealer_by_id"),
    path("api/get_dealers_by_state/<str:state>", views.get_dealers_by_state, name="get_dealers_by_state"),
    path("api/get_reviews/<int:dealer_id>", views.get_dealer_reviews, name="get_dealer_reviews"),
    path("api/get_cars", views.get_all_car_makes, name="get_all_car_makes"),
    path("api/analyze_review", views.analyze_review, name="analyze_review"),
]
