thisdict={
    "name":"qurat",
    "rollno":123,
    "semester":5,
    "colors":["orange","apple","mango"]
}
print(thisdict)
print(len(thisdict))
print(type(thisdict))
#using the dictionary method to create the dictonary

thisdictt = dict(name = "John", age = 36, country = "Norway")
print(thisdictt)
print(thisdictt.keys())
print(thisdictt.values())


print(thisdictt)
print(thisdictt.get("name"))
print(thisdictt["age"])
print(thisdictt.fromkeys(["name", "age", "country"]))
print(thisdictt.items())
print(thisdictt.setdefault("name","John"))

print(thisdictt)
thisdictt.update({"age": 39})
thisdictt.pop("country")