def exercise1():
    sentence = "Python is an interesting programming language"
    print(len(sentence))
    print(sentence[:10])
    print(sentence[-10:])
    sentence = sentence.replace("interesting", "powerful")
    print(sentence.upper())
    print(sentence.lower())

exercise1()

def exercise2():
    name = input("input name: ").capitalize()
    surname = input("input surname: ").capitalize()
    age = int(input("input age: "))
    city = input("input city: ").capitalize()
    favourite_language = input("input favourite language: ").capitalize()
    hobby = input("input hobby: ").capitalize()
    print(f"Name: {name + " " + surname}\nAge: {age}\nCity: {city}\nFavourite programming language: {favourite_language}\nHobby: {hobby}")

exercise2()
