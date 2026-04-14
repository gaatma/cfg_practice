dict_foodtype = {"Fruits":"Mongo", "Protein":"meat"}


print(dict_foodtype["Fruits"])
print(dict_foodtype["Protein"])

dict_foodtype["Fruits"] = "Banana"

print(dict_foodtype["Fruits"])


#adding element in our dictionary
dict_foodtype["cabohydrate"] = "Rice"


#removing elemet from the dictionary
del dict_foodtype["Fruits"]

print(dict_foodtype)

