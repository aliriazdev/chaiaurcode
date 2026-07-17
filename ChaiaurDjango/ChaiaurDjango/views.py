from django.shortcuts import render, redirect
from django.http import HttpResponse

# 1. Home View: Yeh login form (index.html) show karega aur POST hone par handle karega
def home(request):
    if request.method == "POST":
        # Form se username ki value nikaalein
        username = request.POST.get("username")
        # Session mein save karlein taake agle page par use kar sakein
        request.session["user_name"] = username
        # Naye dashboard page par redirect kar dein
        return redirect("dashboard")
        
    return render(request, "index.html")

# 2. Dashboard View: Jahan data show hoga
def dashboard(request):
    # Session se username nikaalein, agar na mile toh default "Guest" rakhein
    username = request.session.get("user_name", "Guest")
    return render(request, "dashboard.html", {"username": username})

def about(request):
    return HttpResponse("hii you are at about page")


def contact(request):
    return HttpResponse("hii you are at contact page")


