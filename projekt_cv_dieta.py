import json

def registration(data):
    login = input("Login: ")
    password = input("Password: ")

    if login and password:
        data[login] = {"password": password, "meals":[]}
        print("Zarejestrowano!")
def login(data):
    login = input("Login: ")
    if login in data:
        print("User found!")
        password = input("Password: ")

        if password == data[login]["password"]:
            print("Welcome,", login, "!")
            return login
        else:
            print("Wrong password!")
            return False
    else:
        print("User is not found!")
        return False

def add_meal(data, user):
    meal = input("Your meal: ")
    protein = int(input("Protein: "))
    carbs = int(input("Carbs: "))
    fat = int(input("Fat: "))
    calories = (protein * 4) + (carbs * 4) + (fat * 9)
    macros = {"Protein": protein, "Carbs": carbs, "Fat": fat}
    meal_data = {"meal": meal, "macros": macros, "calories": calories}
    data[user]["meals"].append(meal_data)

def show_meals(data, user):
    if not data[user]["meals"]:
        print("No meals yet!")
        return
    for i in data[user]["meals"]:
        print("Meal:", i["meal"])
        print("Calories:", i["calories"])
        print("Protein:", i["macros"]["Protein"])
        print("Carbs:", i["macros"]["Carbs"])
        print("Fat:", i["macros"]["Fat"])
        print("=" * 20)

def summary(data, user):
    if not data[user]["meals"]:
        print("No meals yet!")
        return

    sum_protein = 0
    sum_carb = 0
    sum_fat = 0
    sum_calories = (sum_protein * 4) + (sum_carb * 4) + (sum_fat * 9)
    for i in data[user]["meals"]:

        sum_protein += i["macros"]["Protein"]
        sum_carb += i["macros"]["Carbs"]
        sum_fat += i["macros"]["Fat"]
        sum_calories += i["calories"]


    print("Protein:", sum_protein)
    print("Carbs:", sum_carb)
    print("Fat:", sum_fat)
    print("Calories:", sum_calories)

def del_meal(data, user):
    if not data[user]["meals"]:
        print("No meals yet!")
        return
    show_meals(data, user)
    delete = int(input("Meal to delete: "))
    if delete >= 1 and delete <= len(data[user]["meals"]):

        data[user]["meals"].pop(delete - 1)
        print("Meal deleted!")
    else:
        print("Meal does not exist!")
def save(data, user):
    with open("data.json", "w", encoding='utf-8') as plik:
        data = json.dump(data, plik)

try:
    with open("data.json", "r", encoding='utf-8') as plik:
        data = json.load(plik)
except:
    data = {}

while True:
    menu = int(input("1 - Registration\n2 - Login\n3 - Exit\nYour choice: "))
    if menu == 1:
        registration(data)
        save = save(data, user)
        user = login(data)


    elif menu == 2:

        user = login(data)
        while True:
            if user:
                menu1 = int(input("1 - Add meal, 2 - Delete meal, 3 - Show meals, 4 - Summary, 5 - Exit"))
                if menu1 == 1:
                    add_meal(data, user)
                    save(data, user)
                elif menu1 == 2:
                    del_meal(data, user)
                elif menu1 == 3:
                    show_meals(data, user)
                elif menu1 == 4:
                    summary(data, user)
                elif menu1 == 5:
                    print("Program zakończony")
                    break
                #user menu
    elif menu == 3:
        print("Bye!")
        break
    else:
        print("Error")

