import json
from django.http import HttpResponse
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_GET
# from django.template import loader
from .models import User

# from django.contrib.auth import get_user_model
# User = get_user_model()
# user = User.objects.create_user(
#     username=data["username"],
#     email=data["email"],
#     password=data["password"]
# )

@require_GET
def index(request):
    user1 = User.objects.all()
    if user1:
        return HttpResponse(f"Hello, {user1[0].username}!")

    return HttpResponse("Hello, world!")
    

def login(request):
    # template = loader.get_template('todos/login.html')
    # context = {'latest_question_list': latest_question_list}
    # return HttpResponse(template.render(context, request))
    if request.method == "GET":
        context = {}
        return render(request, 'todos/login.html', context)
    if request.method == "POST":
        # print(request.POST.get("username"))
        # print(request)
        # data = json.loads(request.body)
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = User.objects.get(username=username, id=1)
        if(user and user.password == password):
            return JsonResponse({"success": True}, status=200)
        return JsonResponse({"success": False}, status=400)

def new_user(request):
    if request.method == "GET":
        return render(request, 'todos/create_new_user.html')
    if request.method == "POST":
        data = json.loads(request.body)
        username = data.get("username")
        password = data.get("password")
        print(username, password)
        if(username == "asdf" and password == "a"):
            User.objects.create(
                username = username,
                password = password
            )
            return JsonResponse({"success": True}, status=201)
            
        return JsonResponse({"success": False}, status=400)
