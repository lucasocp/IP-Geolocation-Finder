import requests
import webbrowser

ipAddress = ""
url = f"http://ip-api.com/json/{ipAddress}"
response = requests.get(url).json()

if response['status'] == 'success':
    print(f" City: {response['city']}")
    print(f" Country: {response['country']}")
    print(f" ISP: {response['isp']}")
    print(f" TimeZone: {response['timezone']}")
    
    lat = response['lat']
    lon = response['lon']
    mapURL = f"https://www.google.com/maps?q={lat}.{lon}"
    webbrowser.open(mapURL)
 
else:
    print(f"Error: {response.get('message', 'Unknown error')}")
