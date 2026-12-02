import json
import datetime
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_GET, require_POST
# from django.template import loader
from .models import User, Note

# from django.contrib.auth import get_user_model
# User = get_user_model()
# user = User.objects.create_user(
#     username=data["username"],
#     email=data["email"],
#     password=data["password"]
# )

@require_GET
def index(request):
    user_id = request.session.get("user_id")
    username = request.session.get("username")

    if(not user_id or not username):
        return redirect("login")

    notes=Note.objects.all()
    return render(request, "todos/index.html", {
        "username": username,
        "user_id": user_id,
        "notes": notes
    })

@require_GET
def logout(request):
    request.session.flush()
    return redirect("index")
    

def login(request):
    if request.method == "GET":
        context = {}
        return render(request, 'todos/login.html', context)
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = User.objects.get(username=username)
        if (user and user.password == password):
            request.session["user_id"] = user.id
            request.session["username"] = user.username
            return redirect("index")
        return JsonResponse({"success": False}, status=400)

def new_user(request):
    if request.method == "GET":
        return render(request, 'todos/create_new_user.html')
    if request.method == "POST":
        data = json.loads(request.body)
        username = data.get("username")
        password = data.get("password")
        if(username and password):
            User.objects.create(username = username, password = password)
            return JsonResponse({"success": True}, status=201)
            
        return JsonResponse({"success": False}, status=400)

def note(request):
    if request.method == "POST":
        try:
            note = request.POST.get("note")
            user = User.objects.get(id=request.session.get("user_id"))
            if not user:
                raise Exception("Not authenticated")
            Note.objects.create(note=note, owner=user, created_at=datetime.datetime.now())
            return redirect("index")
        except:
            return render(request, "todos/error.html", {"message": "Note creation failed"})
    if request.method == "DELETE":
        try:
            data = json.loads(request.body)
            print(data.get("note_id"))
            Note.objects.filter(id=data.get("note_id")).delete()
            return JsonResponse({"success": True}, status=204)
        except:
            return JsonResponse({"success": False}, status=400)