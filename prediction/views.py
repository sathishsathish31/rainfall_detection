import pickle
import numpy as np
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
import pandas as pd

# Load model once at startup
model_path = 'prediction/ml_model/rainfall_predictionmodel.pkl'
with open(model_path, 'rb') as file:
    model_data = pickle.load(file)
    model =model_data["model"]
    feature_name =model_data["feature_names"]


# ---------- Auth Views ----------
def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username already exists'})
        User.objects.create_user(username=username, password=password)
        return redirect('login')
    return render(request, 'register.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('predict')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')

# ---------- Prediction View ----------
@login_required(login_url='/login/')

# Load the model once when the server starts

def predict_rainfall(request):
    if request.method == 'POST':
        try:
            # Get form inputs
            pressure = float(request.POST['pressure'])
            dewpoint = float(request.POST['dewpoint'])
            humidity = float(request.POST['humidity'])
            cloud = float(request.POST['cloud'])
            sunshine = float(request.POST['sunshine'])
            winddirection = float(request.POST['winddirection'])
            windspeed = float(request.POST['windspeed'])
            # Make prediction
           # features = np.array([[pressure, dewpoint, humidity, cloud, sunshine, winddirection, windspeed]])
            # Create DataFrame with correct column names
            input_df = pd.DataFrame([(
            pressure, dewpoint, humidity, cloud, sunshine, winddirection, windspeed
            )], columns=feature_name)
           
            prediction = model.predict(input_df)

            # Convert to human-readable
            result = "Rainfall Detected" if prediction[0] == 1 else "No Rainfall"

            return render(request, 'result.html', {'result': result})

        except Exception as e:
            return render(request, 'result.html', {'result': f"Error: {str(e)}"})

    return render(request, 'predict.html')
def about(request):
    return render(request, 'about.html')