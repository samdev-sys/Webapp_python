from django.shortcuts import render
import requests

def weather(request):
    data = {}
    if request.method == 'POST':
        city = request.POST.get('city', '').strip()
        if city:
            source = f"http://api.openweathermap.org/data/2.5/weather?q={city}&units=imperial&appid=413842b33180e5a2df2465312f35df2f"
            response = requests.get(source).json()

            if response.get("cod") != "404":
                data = {
                    "country_code": str(response['sys']['country']),
                    "coordinate": f"{response['coord']['lon']} {response['coord']['lat']}",
                    "temp": round((response['main']['temp'] - 32) * 5.0 / 9.0, 2),
                    "humidity": str(response['main']['humidity']),
                }
            else:
                data = {"error": "Ciudad no encontrada"}
        else:
            data = {"error": "Por favor ingresa una ciudad válida"}

    return render(request, 'weather.html', {'data': data})
