'''
In Python, a dictionary is a data structure that is used to store data as a
key-value pair.
This is similar to a real dictionary where you have a word (key) and look up
its definition (value).

Mutable: They can be modified after creation.
● Dynamic: The size (length) of the dictionary can change.
● Indexed by keys: Dictionaries are indexed by a unique key, not a
number.

Adding:
● my_dict["email"] = "alice@gmail.com" adds a new key
"email" to the dictionary with the value "alice@gmail.com"
● my_dict.update({"a": 1}) updates the dictionary with the
key-value pairs supplied.

Removing:
● del my_dict["age"] removes the age key from the dictionary.
● my_dict.pop("age") removes the age key from the dictionary.
● my_dict.clear() removes all key-value pairs from the dictionary.

'''

'''
Methods in dictionary

● keys(): Returns all of the keys in the dictionary
● values(): Returns all of the values in the dictionary
● get("name"): Returns the value for the key "name"
● get("name", "Not Found"): Returns the value for the key
"name" if it exists and "Not Found" if it does not
'''

'''
The JSON structure includes:
● Objects: Similar to Python dictionaries, these are represented by curly
brackets {} and contain key-value pairs.
● Arrays: Similar to Python lists, these are represented by square
brackets [] and represent an ordered list of values.
● Values: These can be strings, numbers, objects, arrays, Boolean, etc.
'''

'''
There is a Python module that allows us to work with JSON data. This is
called json

To convert Python dictionaries to JSON, we use the json.dumps()
function.

'''

'''
pip install => for installation of libraries

pip list => list all installed libraries
'''

'''
API => is a set of rules that allows
different software applications to communicate with each other
'''

'''
HTTP methods are the actions that define the type of operation that can be
performed on the server.

GET: Used to retrieve data from the server.
● POST: Used to send data to the server.
● PUT: Used to update existing data on the server.
● DELETE: Used to remove data from the server.
● PATCH: Used to apply partial updates on data on the server.

Method Purpose Example
GET     Retrieves data                     requests.get(url)
POST    Sends data                         requests.post(url, data)
PUT     Updates data (entire resource)     requests.put(url, updated_data)
DELETE  Removes data                       requests.delete(url)
PATCH   Updates data (partial resource)    requests.patch(url, updated_data)


Status code categories:
● 1xx: Informational
● 2xx: Success
● 3xx: Redirection
● 4xx: Client error
● 5xx: Server error
'''

'''
We use the requests module to make HTTP requests, and to interact
with, and use APIs in Python.
'''