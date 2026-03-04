from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # ------------------------
    # Home / Basic
    # ------------------------
    path("", views.index, name="index"),
    path("demo/<int:Post_id>/", views.demo, name="demo"),

    # ------------------------
    # Redirect examples
    # ------------------------
    path("redirect/", views.saveUser, name="redirect"),
    path("input/", views.inputUser, name="inputUser"),
    path("new_url/", views.new_url_redirect, name="new_url"),
    path("old_url/", views.old_url_redirect, name="old_url"),

    # ------------------------
    # List & Task
    # ------------------------
    path("list/", views.show_list, name="show_list"),
    path("task/", views.task_page, name="task"),

    # ------------------------
    # Job form
    # ------------------------
    path("job/", views.job_form, name="job_form"),

    # ------------------------
    # Authentication
    # ------------------------
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="blog/login.html"
        ),
        name="login"
    ),

    path(
        "logout/",
        auth_views.LogoutView.as_view(
            template_name="blog/logout.html"
        ),
        name="logout"
    ),

    path(
        "register/",
        views.register_user,
        name="register"
    ),

    path(
        "logout-done/",
        auth_views.TemplateView.as_view(
            template_name="blog/logout.html"
        ),
        name="logout_done"
    ),
]