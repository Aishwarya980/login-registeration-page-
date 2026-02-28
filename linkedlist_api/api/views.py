
from django.shortcuts import render
from django.http import JsonResponse

from django.views.decorators.csrf import csrf_exempt
from .models import StudentUser
# Create your views here.
import json

@csrf_exempt
def register_page(request):
    if request.method =='POST':
        data=json.loads(request.body)
        fname =data.get('FirstName')
        lname =data.get('LastName')
        email =data.get('Email')
        password =data.get('Password')
        if StudentUser.objects.filter(Email=email).exists():
            return JsonResponse({'message':'email already exists'},status=400)
        StudentUser.objects.create(FirstName=fname,LastName=lname ,Email=email,Password=password)
        return JsonResponse({'message':'user registered successfully'},status= 201)

@csrf_exempt
def login(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        email =data.get('Email')
        password =data.get('Password')
        try:
            user = StudentUser.objects.get(Email=email,Password = password)
            return JsonResponse({'message':'Logged in Successfully','userId':user.id,'username':user.FirstName},status=200)
        except:
            return JsonResponse({'message':'Invalid Credentials'},status=401)