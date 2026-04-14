#Import requests
import requests

# Make a get requests
response = requests.get('https://catfact.ninja/fact')

#print the response
print(response.json())