
print("=== Smart school day planner ===")
print("Answer 3 quick questions and I will plan your day \n")

day = input("What day is it? (Monday to Sunday):  ").strip().capitalize()
weather = input("What is the weather? (sunny / rainy / cloudy):  ").strip().lower()
homework = input("Is your homework done? (yes/no):  ").strip().lower()

print()
print(f"=== Your plan for {day} ===")
print("-" * 35)

if day in ("Saturday", "Sunday"):
    print("Day type  : Weekend - enjoy your free time")
elif day == "Monday":
    print("Day type  : First day of the week - Pack your weekly planner!")
elif day == "Friday":
    print("Day type  : Last school day - make sure to finish homework")
elif day in ("Tuesday", "Wednesday", "Thursday"):
    print("Day type  : Regular school days, start focused!")
else:
    print("Day type  : Not recognised, please check spelling")

if weather == "sunny" and homework == "yes":
    print("After school: Head to the park - great weather and homework is done")

if weather == "rainy" or weather == "cloudy":
    print("Weather tip: Pack your umbrella, it may get rainy")

if homework != "yes":
    print("Homework not done yet, finish it before doing anything else!")

if weather == "rainy" and homework != "yes":
    print("Best plan - stay in, finish homework, then do whatever you like!")
elif weather == "sunny" and homework == "yes" and day not in ("Saturday", "Sunday"):
    print("Best plan - all set for a great school day!")
elif day in ("Saturday", "Sunday") and weather == "sunny":
    print("Best plan - perfect weekend weather - do whatever you want!")
else:
    print("Best plan - take it one step at a time - you have got this!")

print()
print("Plan complete! Have a wonderful day!")
