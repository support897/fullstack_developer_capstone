import json
from django.http import JsonResponse, HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt
from .models import Dealer, Review, CarMake

def dealer_json(d):
    return {"id": d.id, "city": d.city, "state": d.state,
            "address": d.address, "zip": d.zip_code,
            "lat": round(30.0 + d.id * 0.37, 4), "long": round(-80.0 - d.id * 0.53, 4),
            "short_name": d.name.split()[0], "full_name": d.name}

def review_json(r):
    return {"id": r.id, "name": r.name, "dealership": r.dealer_id,
            "review": r.review, "purchase": r.purchase,
            "purchase_date": "2024-06-15", "car_make": "Toyota",
            "car_model": "Camry", "car_year": 2024, "sentiment": r.sentiment}

def sentiment_of(text):
    t = text.lower()
    if any(w in t for w in ["fantastic", "great", "excellent", "amazing", "love", "best"]):
        return "positive"
    if any(w in t for w in ["bad", "terrible", "awful", "worst", "poor"]):
        return "negative"
    return "neutral"

@csrf_exempt
def login_user(request):
    data = json.loads(request.body or "{}")
    user = authenticate(username=data.get("userName"), password=data.get("password"))
    if user:
        login(request, user)
        return JsonResponse({"userName": user.username, "status": "Authenticated"})
    return JsonResponse({"userName": data.get("userName"), "status": "Authentication failed"}, status=401)

def logout_user(request):
    logout(request)
    return JsonResponse({"userName": ""})

@csrf_exempt
def register_user(request):
    data = json.loads(request.body or "{}")
    user = User.objects.create_user(username=data["userName"], first_name=data.get("firstName",""),
        last_name=data.get("lastName",""), email=data.get("email",""), password=data["password"])
    login(request, user)
    return JsonResponse({"userName": user.username, "status": "Registered"})

def get_dealers(request):
    return JsonResponse({"status": 200, "dealers": [dealer_json(d) for d in Dealer.objects.all()]})

def get_dealer_by_id(request, dealer_id):
    d = get_object_or_404(Dealer, pk=dealer_id)
    return JsonResponse({"status": 200, "dealer": dealer_json(d)})

def get_dealers_by_state(request, state):
    dealers = Dealer.objects.filter(state__iexact=state)
    return JsonResponse({"status": 200, "dealers": [dealer_json(d) for d in dealers]})

def get_dealer_reviews(request, dealer_id):
    reviews = Review.objects.filter(dealer_id=dealer_id)
    return JsonResponse({"status": 200, "reviews": [review_json(r) for r in reviews]})

def get_all_car_makes(request):
    makes = [{"CarMake": m.name, "CarModel": model.name, "Year": model.year}
             for m in CarMake.objects.all() for model in m.models.all()]
    return JsonResponse({"CarModels": makes})

def analyze_review(request):
    text = request.GET.get("text", "")
    return JsonResponse({"sentiment": sentiment_of(text)})

@csrf_exempt
def add_review(request, dealer_id):
    if request.method == "POST":
        dealer = get_object_or_404(Dealer, pk=dealer_id)
        text = request.POST.get("review", "")
        Review.objects.create(dealer=dealer, user=request.user if request.user.is_authenticated else None,
            name=request.user.username if request.user.is_authenticated else "Guest",
            review=text, purchase=request.POST.get("purchase") == "on", sentiment=sentiment_of(text))
        return redirect(f"/djangoapp/dealer/{dealer_id}")
    return render(request, "djangoapp/post_review.html", {"dealer": get_object_or_404(Dealer, pk=dealer_id)})

def index(request):
    state = request.GET.get("state")
    dealers = Dealer.objects.filter(state__iexact=state) if state else Dealer.objects.all()
    return render(request, "djangoapp/index.html", {"dealers": dealers, "state": state or ""})

def dealer_detail(request, dealer_id):
    dealer = get_object_or_404(Dealer, pk=dealer_id)
    return render(request, "djangoapp/dealer.html", {"dealer": dealer, "reviews": dealer.reviews.all()})

def login_page(request):
    if request.method == "POST":
        user = authenticate(username=request.POST.get("username"), password=request.POST.get("password"))
        if user:
            login(request, user)
            return redirect("/djangoapp/")
    return render(request, "djangoapp/login.html")

def logout_page(request):
    logout(request)
    return redirect("/djangoapp/")


def analyze_review_text(request, text):
    return JsonResponse({"sentiment": sentiment_of(text)})
