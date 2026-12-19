#clear() with dict e.g:-
num = {
    "name": "jeevan",
    "age":18
}
num.clear()
print(num)
#this return {} empty dict but we can add new information even it's clear first e.g:-
num["name"] = "Aashish"
num["age"] = 18
print(num)#even after clear it first we can add new information.
