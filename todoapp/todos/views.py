import json
import datetime
import nh3
import logging
from django.db import IntegrityError
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_GET, require_http_methods
from django.contrib.auth import authenticate, login, password_validation
from django.core.exceptions import ValidationError
# Fix for flaw 2 (A02_2021-Cryptographic_Failures)
# from django.contrib.auth.models import User
#
# !!! Also comment next line for the flaw 2 fix
from .models import User
from .models import Note

ALLOWED_HTML_TAGS={"b", "i", "strong", "p", "br", "hr", "ul", "li"}

logger = logging.getLogger(__name__)

@require_GET
def index_view(request):
    try:
        # Fix for flaw 2 (A02_2021-Cryptographic_Failures)
        # if(request.user is None or not request.user.is_authenticated):
        #     return redirect("login_view")
        # user_id = request.user.id
        # username = request.user.username
        # 
        # !!! Also comment next 4 lines for the flaw 2 fix
        user_id = request.session.get("user_id")
        username = request.session.get("username")
        if(not user_id or not username):
            return redirect("login_view")
        
        # Fix for flaw 5 (A09_2021-Security_Logging_and_Monitoring_Failures)
        # logger.info(f"User ({user_id}) requested todo list page")

        notes=Note.objects.filter(owner=user_id)
        # Fix for flaw 3 (A03_2021-Injection)
        # for note in notes:
        #     note.note = nh3.clean_text(note.note, tags=ALLOWED_HTML_TAGS)
        return render(request, "todos/index.html", {
            "username": username,
            "user_id": user_id,
            "notes": notes
        })
    except Exception as e:
        # Fix for flaw 5 (A09_2021-Security_Logging_and_Monitoring_Failures)
        # logger.warning(e)
        return render(request, "todos/error.html", {"message": "Something went wrong"})

@require_GET
def logout_view(request):
    # Fix for flaw 2 (A02_2021-Cryptographic_Failures)
    # user_id = request.user.id
    # !!! Also comment next line for the flaw 2 fix
    user_id = request.session.get("user_id")

    # Fix for flaw 5 (A09_2021-Security_Logging_and_Monitoring_Failures)
    # logger.info(f"User ({user_id}) logged out")

    request.session.flush()
    return redirect("index_view")
    
@require_http_methods(["GET", "POST"])
def login_view(request):
    if request.method == "GET":
        return render(request, 'todos/login.html')
    if request.method == "POST":
        try:
            username = request.POST.get("username")
            password = request.POST.get("password")
            # Fix for flaw 2 (A02_2021-Cryptographic_Failures)
            # user = authenticate(request=request, username=username, password=password)
            # if user is None:
            #     raise Exception("Incorrect credentials")
            # login(request, user)
            #
            # !!! Also comment next 3 lines for the flaw 2 fix
            user = User.objects.get(username=username, password=password)
            request.session["user_id"] = user.id
            request.session["username"] = user.username

            # Fix for flaw 5 (A09_2021-Security_Logging_and_Monitoring_Failures)
            # logger.info(f"User ({user.id}) logged in")

            return redirect("index_view")
        except:
            # Fix for flaw 5 (A09_2021-Security_Logging_and_Monitoring_Failures)
            # logger.warning(f"Failed login attempt")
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
                # Fix for flaw 4 (A07_2021-Identification_and_Authentication_Failures)
                # password_validation.validate_password(password, user=User(username=username))
                
                # Fix for flaw 2 (A02_2021-Cryptographic_Failures)
                # user = User.objects.create_user(username = username, password = password)
                #
                # !!! Also comment next line for the flaw 2 fix
                User.objects.create(username = username, password = password)
                user = User.objects.get(username=username)

                # Fix for flaw 5 (A09_2021-Security_Logging_and_Monitoring_Failures)
                # logger.info(f"New user ({user.id}) created")

                return JsonResponse({"success": True}, status=201)
            return JsonResponse({"success": False}, status=400)
        except IntegrityError as e:
            # Fix for flaw 5 (A09_2021-Security_Logging_and_Monitoring_Failures)
            # logger.warning(e)
            return JsonResponse({"success": False, "message": str(e)}, status=409)
        except ValidationError as e:
            # Fix for flaw 5 (A09_2021-Security_Logging_and_Monitoring_Failures)
            # logger.warning(e)
            return JsonResponse({"success": False, "message": str(e)}, status=400)
        except Exception as e:
            # Fix for flaw 5 (A09_2021-Security_Logging_and_Monitoring_Failures)
            # logger.warning(e)
            return JsonResponse({"success": False}, status=500)

@require_http_methods(["DELETE", "POST"])
def note(request):
    if request.method == "POST":
        try:
            note = request.POST.get("note")
            # Fix for flaw 2 (A02_2021-Cryptographic_Failures)
            # if(request.user is None or not request.user.is_authenticated):
            #     raise Exception("Not authenticated")
            # user = request.user
            #
            # !!! Also comment next 3 lines for the flaw 2 fix
            user = User.objects.get(id=request.session.get("user_id"))
            if not user:
                raise Exception("Not authenticated")
            
            # Fix for flaw 3 (A03_2021-Injection)
            # note = nh3.clean_text(note, tags=ALLOWED_HTML_TAGS)
            Note.objects.create(note=note, owner=user, created_at=datetime.datetime.now())

            # Fix for flaw 5 (A09_2021-Security_Logging_and_Monitoring_Failures)
            # logger.info(f"User ({user.id}) created a note")

            return redirect("index_view")
        except Exception as e:
            # Fix for flaw 5 (A09_2021-Security_Logging_and_Monitoring_Failures)
            # logger.warning(e)
            return render(request, "todos/error.html", {"message": "Note creation failed"})
    if request.method == "DELETE":
        try:
            data = json.loads(request.body)
            # Fix for flaw 2 (A02_2021-Cryptographic_Failures) this is just added for flaw 1 compatibility
            # if(request.user is None or not request.user.is_authenticated):
            #     raise Exception("Not authenticated")
            # user_id = request.user.id
            #
            # !!! Also comment next line for the flaw 2 fix
            user_id = request.session.get("user_id")
            
            # Fix for flaw 1 (A01_2021-Broken_Access_Control)
            # if(not user_id):
            #     raise Exception("Not authenticated")
            # Note.objects.filter(id=data.get("note_id"), owner=user_id).delete()
            #
            # !!! Also comment next line for the flaw 1 fix
            Note.objects.filter(id=data.get("note_id")).delete()

            # Fix for flaw 5 (A09_2021-Security_Logging_and_Monitoring_Failures)
            # logger.info(f"User ({user_id}) deleted a note")

            return JsonResponse({"success": True}, status=204)
        except Exception as e:
            # Fix for flaw 5 (A09_2021-Security_Logging_and_Monitoring_Failures)
            # logger.warning(e)
            return JsonResponse({"success": False}, status=403)
