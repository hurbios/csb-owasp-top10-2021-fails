import json
import datetime
from django.db import IntegrityError
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_GET, require_http_methods
from .models import User, Note


@require_GET
def index(request):
    user_id = request.session.get("user_id")
    username = request.session.get("username")

    if(not user_id or not username):
        return redirect("login")

    notes=Note.objects.filter(owner=user_id)
    # Fix for vulnerability 3 (A03_2021-Injection)
    # import nh3
    # for note in notes:
    #     note.note = nh3.clean_text(note.note, tags={"b", "i", "strong", "p", "br", "hr", "ul", "li"})
    return render(request, "todos/index.html", {
        "username": username,
        "user_id": user_id,
        "notes": notes
    })

@require_GET
def logout(request):
    request.session.flush()
    return redirect("index")
    
@require_http_methods(["GET", "POST"])
def login(request):
    if request.method == "GET":
        return render(request, 'todos/login.html')
    if request.method == "POST":
        try:
            username = request.POST.get("username")
            password = request.POST.get("password")
            user = User.objects.get(username=username, password=password)
            request.session["user_id"] = user.id
            request.session["username"] = user.username
            return redirect("index")
        except:
            return render(request, "todos/error.html", {"message": "Incorrect credentials"})

@require_http_methods(["GET", "POST"])
def new_user(request):
    if request.method == "GET":
        return render(request, 'todos/create_new_user.html')
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            username = data.get("username")
            password = data.get("password")
            if(username and password):
                if User.objects.filter(username=username).exists():
                    raise IntegrityError(f"User {username} already exists")
                User.objects.create(username = username, password = password)
                return JsonResponse({"success": True}, status=201)
            return JsonResponse({"success": False}, status=400)
        except IntegrityError as e:
            print(e)
            return JsonResponse({"success": False, "message": str(e)}, status=409)
        except:
            return JsonResponse({"success": False}, status=500)

@require_http_methods(["DELETE", "POST"])
def note(request):
    if request.method == "POST":
        try:
            note = request.POST.get("note")
            user = User.objects.get(id=request.session.get("user_id"))
            if not user:
                raise Exception("Not authenticated")
            # Fix for vulnerability 3 (A03_2021-Injection)
            # import nh3
            # note = nh3.clean_text(note, tags={"b", "i", "strong", "p", "br", "hr", "ul", "li"})
            Note.objects.create(note=note, owner=user, created_at=datetime.datetime.now())
            return redirect("index")
        except:
            return render(request, "todos/error.html", {"message": "Note creation failed"})
    if request.method == "DELETE":
        try:
            data = json.loads(request.body)
            # Note.objects.filter(id=data.get("note_id"), owner=request.session.get("user_id")).delete()
            Note.objects.filter(id=data.get("note_id")).delete()
            return JsonResponse({"success": True}, status=204)
        except:
            return JsonResponse({"success": False}, status=400)
