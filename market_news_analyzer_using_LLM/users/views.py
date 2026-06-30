from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .news_scraper import get_latest_news
from .stocks import get_stock_price
from .gemini_api import generate_response
from django.shortcuts import render, HttpResponse
from django.contrib import messages
from .forms import UserRegistrationForm
from .models import UserRegistrationModel
from django.conf import settings
import warnings
import logging
warnings.filterwarnings('ignore')
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def UserRegisterActions(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            logger.info('Data is Valid')
            form.save()
            messages.success(request, 'You have been successfully registered')
            form = UserRegistrationForm()
            return render(request, 'UserRegistrations.html', {'form': form})
        else:
            messages.success(request, 'Email or Mobile Already Existed')
            logger.error("Invalid form")
    else:
        form = UserRegistrationForm()
    return render(request, 'UserRegistrations.html', {'form': form})

# User Login View
def UserLoginCheck(request):
    if request.method == "POST":
        loginid = request.POST.get('loginid')
        pswd = request.POST.get('pswd')
        logger.info(f"Login ID = {loginid}, Password = {pswd}")
        try:
            check = UserRegistrationModel.objects.get(loginid=loginid, password=pswd)
            status = check.status
            logger.info(f'Status is = {status}')
            if status == "activated":
                request.session['id'] = check.id
                request.session['loggeduser'] = check.name 
                request.session['loginid'] = loginid
                request.session['email'] = check.email
                logger.info(f"User id {check.id}, status {status}")
                return render(request, 'users/home.html', {})
            else:
                messages.success(request, 'Your Account Not at activated')
                return render(request, 'UserLogin.html')
        except Exception as e:
            logger.error(f'Exception is {str(e)}')
            messages.success(request, 'Invalid Login id and password')
    return render(request, 'UserLogin.html', {})

# # User Home View
# def UserHome(request):
#     return render(request, 'users/UserHomePage.html', {})


def home(request):
    return render(request, "home.html")

def news_view(request):
    news = get_latest_news(limit=12)
    return render(request, "users/news.html", {"news": news})

@csrf_exempt
def sentiment_view(request):
    result = None
    if request.method == "POST":
        text = request.POST.get("text", "").strip()
        if text:
            prompt = f"Analyze the sentiment of the following financial news text. Reply with one word: Positive, Negative, or Neutral.\n\nText:\n{text}"
            result = generate_response(prompt)
    return render(request, "users/analysis.html", {"sentiment": result})

@csrf_exempt
def summary_view(request):
    result = None
    if request.method == "POST":
        text = request.POST.get("text", "").strip()
        if text:
            prompt = f"Summarize the following financial article into 3 concise bullet points for a trader:\n\n{text}"
            result = generate_response(prompt)
    return render(request, "users/analysis.html", {"summary": result})

@csrf_exempt
def qa_view(request):
    result = None
    if request.method == "POST":
        question = request.POST.get("question", "").strip()
        context = request.POST.get("context", "").strip()
        if question:
            if context:
                prompt = f"Use the context to answer the question concisely.\nContext:\n{context}\n\nQuestion:\n{question}"
            else:
                prompt = f"Answer the following financial question concisely:\n\n{question}"
            result = generate_response(prompt)
    return render(request, "users/analysis.html", {"answer": result})

@csrf_exempt
def stock_view(request):
    price = None
    symbol = None
    error = None

    if request.method == "POST":
        symbol = request.POST.get("symbol", "").strip().upper()
        if symbol:
            price = get_stock_price(symbol)
            if price is None:
                error = f"Price not available for '{symbol}'. Please check the symbol."
    return render(request, "users/stocks.html", {"price": price, "symbol": symbol, "error": error})

from django.contrib.auth import logout

def logout_view(request):
    logout(request)               # remove all user session data
    return render(request, "UserLogin.html")   # redirect to your login page


