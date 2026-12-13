from math import sqrt

def exercise1():
    side1 = int(input("შეიყვანეთ პირველი კათეტის სიგრძე: "))

    side2 = int(input("შეიყვანეთ მეორე კათეტის სიგრძე: "))
    h = sqrt(side1**2 + side2**2)
    s = (side1 * side2) / 2
    print(f"ჰიპოტენუზის სიგრძეა {h}სმ, ფართობი არის {s}სმ. კვ.")


def exercise2():
    seconds = int(input("შეიყვანეთ წამების რაოდენობა: "))
    hours = seconds // 3600
    mins = (seconds - (hours * 3600)) // 60
    seconds_part = seconds - hours * 3600 - mins * 60
    print(f"{hours} საათი, {mins} წუთი და {seconds_part} წამი")
