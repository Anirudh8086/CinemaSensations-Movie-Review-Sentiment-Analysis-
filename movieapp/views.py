from django.shortcuts import render,redirect,HttpResponse,HttpResponseRedirect
from .models import *
from django.contrib.auth import authenticate
from django.contrib import messages

# Create your views here.
def index(request):
    return render(request,'homev3.html')

def login(request):
    if request.POST:
        username = request.POST['username']
        password = request.POST['password']
        print(username,"####",password)
        user=authenticate(username=username , password=password)
        print(user)
        if user is not None:
            if user.usertype=="admin":
                id=user.id
                request.session['uid']=id
                request.session['type']='admin'
                messages.info(request,"Login Successfully")
                return redirect("/adminHome")
            elif user.usertype=="user":
                id=user.id
                request.session['uid']=id
                request.session['type']='user'
                messages.info(request,"Login Successfully")
                return redirect("/userHome")
            else:
                messages.info(request,"Invalid Username or password")
                return redirect('/login')
            
        else:
            messages.info(request,"Invalid Username or password")
            return redirect('/login')
    return render(request,'login.html')

def register(request):
    if request.POST:
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        image = request.FILES.get('image')
        password = request.POST['password']

        if Login.objects.filter(username=email, password=password).exists():
            print("already exist")
            messages.info(request, "User Already Exist")
        else:
            if Registration.objects.filter(Email=email, phone=phone).exists():
                print("already exist")
                messages.info(request, "User Already Exist")
            else:
                user = Login.objects.create_user(username=email, password=password, usertype="user", viewpassword=password)
                user.save()
                reg = Registration.objects.create(name=name, Email=email, phone=phone, image=image, user=user)
                reg.save()
                messages.info(request, "Registration Completed Successfully")
        return redirect('/login')
    return render(request, 'register.html')

############## ADMIN ##################

def adminHome(request):
    return render(request,'Admin/homev1.html')

def add_movie(request):
    if request.POST:
        name=request.POST['name']
        review=request.POST['review']
        genre=request.POST['genre']
        director=request.POST['director']
        writer=request.POST['writer']
        stars=request.POST['stars']
        releasedate=request.POST['r_date']
        image=request.FILES.get('image')
        if Movie.objects.filter(name=name).exists():
            messages.error(request,"Movie already exists!")
        else:
            movie=Movie.objects.create(name=name,review=review,genre=genre,director=
                                       director,writer=writer,stars=stars,release=releasedate,image=image)
            movie.save()
            messages.success(request,"Successfuly added the movie.")
            return redirect('/view_movie')
    return render(request,'Admin/add_movie.html')

def view_movie(request):
    m=Movie.objects.all()
    return render(request,'Admin/movielist.html',{'m':m})

def detail_admin(request):
    id = request.GET.get('id')
    n = Movie.objects.get(id=id)
    reviews=add_review.objects.filter(movie=n)
    for review in reviews:
            review.sentiment = analyze_sentiment(review.review)
        
    plot_base64 = generate_and_get_plot(id)
    return render(request,'Admin/moviesingle.html',{"n":n,"reviews":reviews,'plot_base64':plot_base64})







#################  USER   ########################

def userHome(request):
    return render(request,'User/homev2.html')

def view_movie_user(request):
    m=Movie.objects.all()
    return render(request,'User/movielist.html',{'m':m})

import nltk
import matplotlib.pyplot as plt
from nltk.sentiment.vader import SentimentIntensityAnalyzer

nltk.download('vader_lexicon')

def analyze_sentiment(review):
    sia = SentimentIntensityAnalyzer()
    sentiment_scores = sia.polarity_scores(review)
    
    if sentiment_scores['compound'] >= 0.5:
        return 'Very Positive'
    elif 0.1 <= sentiment_scores['compound'] < 0.5:
        return 'Positive'
    elif -0.1 < sentiment_scores['compound'] < 0.1:
        return 'Neutral'
    elif -0.5 <= sentiment_scores['compound'] < -0.1:
        return 'Negative'
    else:
        return 'Very Negative'

import base64
from io import BytesIO
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import matplotlib.pyplot as plt

def generate_and_get_plot(movie_id):
    reviews = add_review.objects.filter(movie_id=movie_id)
    sentiments = [analyze_sentiment(review.review) for review in reviews]

    sentiment_counts = {
        'Very Negative': sentiments.count('Very Negative'),
        'Negative': sentiments.count('Negative'),
        'Neutral': sentiments.count('Neutral'),
        'Positive': sentiments.count('Positive'),
        'Very Positive': sentiments.count('Very Positive')
    }

    labels = sentiment_counts.keys()
    values = sentiment_counts.values()

    fig, ax = plt.subplots()
    ax.plot(labels, values, marker='o')  # Using plot instead of bar
    ax.set_xlabel('Sentiment')
    ax.set_ylabel('Number of Reviews')
    ax.set_title('Sentiment Analysis of User Reviews')

    plot_data = BytesIO()
    fig.savefig(plot_data, format='png')
    plt.close(fig)

    plot_data.seek(0)
    plot_base64 = base64.b64encode(plot_data.read()).decode()

    return plot_base64



def detail(request):
    id = request.GET.get('id')
    n = Movie.objects.get(id=id)
    reviews=add_review.objects.filter(movie=n)
    for review in reviews:
            review.sentiment = analyze_sentiment(review.review)
        
    plot_base64 = generate_and_get_plot(id)

    return render(request,'User/moviesingle.html',{"n":n,"reviews":reviews,'plot_base64':plot_base64})

def addreview(request):
    uid = request.session['uid']
    mid = request.GET.get("mid")
    print(mid)
    user = Registration.objects.get(user=uid)
    movie = Movie.objects.get(id=mid)
    
    if request.method == "POST":
        title = request.POST['title']
        print('title')
        review = request.POST['review']
        print('review')
        rating = request.POST.get('rating')
        
        if rating and review and title:
            re = add_review.objects.create(title=title, rating=rating, review=review, user=user, movie=movie)
            re.save()
            
            # Update movie reviews count and average rating
            movie.reviews_count = add_review.objects.filter(movie=movie).count()
            ratings = [r.rating for r in add_review.objects.filter(movie=movie) if r.rating is not None]
            total_ratings = sum(ratings)
            movie.average_rating = total_ratings / movie.reviews_count if movie.reviews_count > 0 else 0
            movie.save()
            
            return redirect("/view_movie_user")
    
    return render(request, 'User/add_review.html')


# def analyze_and_plot_sentiment_user(request):
#         id = request.GET.get('id')
#         reviews = Review.objects.filter(movie__id=id)
        
#         for review in reviews:
#             review.sentiment = analyze_sentiment(review.review)
        
#         plot_base64 = generate_and_get_plot(id)
        

        
#         context = {
#             'plot_base64': plot_base64,
            
#         }
#         return redirect(request, 'User/sentiment_analysis_user.html', context)