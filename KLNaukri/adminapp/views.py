from django.shortcuts import render

# Create your views here.
def adminapphomepage(request):
    return render(request,'adminapp/adminhomepage.html')
def printer(request):
    myinput=""
    if request.method == 'POST':
        myinput = request.POST['klu']
    a1={'klu':myinput}
    return render(request,'adminapp/printer.html',a1)
def timetable(request):
  return render(request,'adminapp/timetable.html')
def time1(request):
  return render(request,'adminapp/time1.html')
import pytz
import datetime
def time1(request):
    if request.method == 'POST':
        klu = request.POST.get['klu']
        time1=pytz.timezone('klu')
        print("Current Time is :", datetime.datetime.now(time1))
    return render(request,'adminapp/time1.html')
import requests
def weather1(request):
   weather_data = {}
   error_message = ""
   if request.method == "POST":
        city = request.POST.get('city')
        api_key = "d683f25ae68933f877f58aa0dfa0f607"
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url).json()
        if "main" in response:
            weather_data = {
                "city": city,
                "temperature": response["main"]["temp"],
                "description": response["weather"][0]["description"],
                "humidity": response["main"]["humidity"]
            }
        else:
            error_message = "Wrong Input / No City Found"
            return render(request, "adminapp/weather.html", {
        "weather": weather_data,
        "error": error_message
    })