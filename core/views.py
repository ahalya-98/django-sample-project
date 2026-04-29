from django.shortcuts import render, redirect

def login_view(request):
    error = ""

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if username == "admin" and password == "1234":
            return redirect('/home/')
        else:
            error = "Invalid Username or Password"
#branch
    return render(request, "login.html", {"error": error})


def home_view(request):
    return render(request, "home.html")
