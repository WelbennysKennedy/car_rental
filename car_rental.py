import os

drive_cars = [("Ford Mustang", 100),
       ("Chevrolet Camaro", 90),
       ("Dodge Charger", 80),
       ("BMW M3", 120),
       ("Audi R8", 150),
       ("Mercedes-Benz C-Class", 110),
       ("Lamborghini Huracan", 200),
       ("Porsche 911", 180),
       ("Ferrari 488", 250),
       ("Tesla Model S", 130)
       ]

rented_cars = []



def shows_list_of_cars(lista_of_cars):
    for i, car in enumerate(lista_of_cars):
        print("{} - {}: ${}/day".format(i + 1, car[0], car[1]))


while True:
    os.system("cls")
    print("=================================")
    print("Welcome to the Car Rental Shop!")
    print("=================================")
    print("What do you want to do?")
    print("0 - Show Available Cars | 1 - Rent a car | 2 - Return a car")
    user = int(input())

    os.system("cls")
    if user == 0:
        shows_list_of_cars(drive_cars)
        print("==================================")
        print("Select the code for the desired car.")
        code_car = int(input()) - 1
        print("How many days do you want to rent this car?")
        days = int(input())
        os.system("cls")

        print("You have selected the {} for {} days. The total cost will be ${}.".format(drive_cars[code_car][0], days, days * drive_cars[code_car][1]))

        print("==================================")

        print("Do you want to confirm the rental? (y/n)")
        if input() == "y":
            print("Congratulations, you rented it {} for {} days. The total cost will be ${}.".format(drive_cars[code_car][0], days, drive_cars[code_car][1] * days))
            print("==================================")
            rented_cars.append(drive_cars.pop(code_car))


    elif user == 2:
        if len(rented_cars) == 0:
            print("You have no cars to return.")
        else:
            print("Here is a list of rental cars; which one would you like to return?")
            shows_list_of_cars(rented_cars)
            print("Choose the code for the car to be returned.")
            code_car = int(input()) - 1
            print("Do you want to confirm the return of {}? (y/n)".format(rented_cars[code_car][0]))
            if input().lower() == "y":
                drive_cars.append(rented_cars.pop(code_car))
                print("Thank you for returning the car {}.".format(drive_cars[-1][0]))
            
    print("")
    print("=================================")
    print("Do you want to continue? (y/n)")
    if input() == "n":
        break

    

    




