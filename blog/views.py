from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm

# ------------------------
# Home Page
# ------------------------
def index(request):
    return render(request, "blog/index.html", {
        "name": "kavya"
    })

# ------------------------
# Demo URL with parameter
# ------------------------
def demo(Post_id):
    return HttpResponse(f"This is For sandy ! Post Id is {Post_id}")

# ------------------------
# Redirect Examples
# ------------------------
def saveUser():
    return redirect("inputUser")

def inputUser():
    return HttpResponse("This is For Redirect URL")

def old_url_redirect():
    return redirect("new_url")

def new_url_redirect():
    return HttpResponse("This is For New URL")

# ------------------------
# List Example
# ------------------------
def show_list(request):
    data = ["Apple", "Banana", "Mango", "Orange"]
    return render(request, "blog/list.html", {"data": data})

# ------------------------
# Job Form
# ------------------------
def job_form(request):
    return render(request, "blog/job_form.html")

# ------------------------
# Task Page (list, tuple, set, dict)
# ------------------------
def task_page(request):
    context = {
        "my_list": ["Apple", "Banana", "Mango"],
        "my_tuple": ("Python", "Django", "HTML"),
        "my_set": {"Red", "Green", "Blue"},
        "my_dict": {
            "name": "Kavya",
            "course": "Django",
            "city": "Chennai",
        }
    }
    return render(request, "blog/task.html", context)

# ------------------------
# Register User
# ------------------------
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm

def index(request):
    return render(request, "blog/index.html")

def register_user(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserCreationForm()

    return render(request, "blog/register.html", {"form": form})