import json

#Python dictionary
my_dict = {"Fruits":"Mongo", "Protein":"meat"}

#converted to a JSON object using json.dumps

my_json = json.dumps(my_dict)

print(my_json)

#To convert JSON to Python dictionaries use the json.loads() function

my_json = '''{
      "name": "Alice",
      "age": 30,
      "city":"New York"
}'''

my_dict = json.loads(my_json)