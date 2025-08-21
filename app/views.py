from django.shortcuts import render
import requests



# Create your views here.
def index(request):
    
    city=request.GET.get('city','Satara')

    
    api_key= '623c6e47d647a78155d3fb1885676515'
    api_url= f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric'

    print(api_url)
    api= requests.get(api_url).json()

    temperature=api['main']['temp']

    city=api['name']

    country=api['sys']['country']

    wind_speed=api['wind']['speed']

    humidity=api['main']['humidity']

    icon_id= api['weather'][0]['icon']
    weather= api['weather'][0]['main']
    description= api['weather'][0]['description']

    icon_url= f'https://openweathermap.org/img/wn/{icon_id}@2x.png'
   

    return render(request, 'index.html',{'temperature':temperature, 'city':city,'country': country,'wind_speed':wind_speed,'humidity':humidity,'weather':weather,'description':description,'icon_url':icon_url})
