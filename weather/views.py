from django.shortcuts import render, HttpResponse
import json
import requests

# Create your views here.

def weather(request):
    # This is a placeholder for the weather view logic
    # You can replace this with actual weather data fetching and processing
    if request.method =='POST':
        city =request.post[city]
        source="http://api.openweathermap.org/data/2.5/weather?q={}&units=imperial&appid=413842b33180e5a2df2465312f35df2f"
        list_of_data = requests.get(source.format(city)).json()

        data={
            "country_code ":str(list_of_data['sys']['country']),
            "coordinate":str(list_of_data['coord']['lon']) + ' ' + str(list_of_data['coord']['lat']),
            "temp":round((list_of_data['main']['temp']-32)*5.0/9.0, 2),
            "humidity":str(list_of_data['main']['humidity']),
        }
    else:
        data = {
            
        }

    return render(request, 'weather.html', {'data': data})