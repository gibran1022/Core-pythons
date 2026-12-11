available_eggs = 1
available_flour = 2
available_sugar = 3

def check_kitchen_stock():
    total_items = available_eggs + available_flour + available_sugar
    print(f'The kitchen has {total_items} total items:')
    print(f'- {available_eggs} eggs')
    print(f'- {available_flour} flour')
    print(f'- {available_sugar} sugar')


def user_typed():
    eggs = available_eggs
    flour = available_flour
    sugar = available_sugar

    user_input = input("what ingredients do you want to use? ")
    output = user_input

    if output == "egg":
        print(f'You have {available_eggs} egg available!')
        user_input = input("Do you want to use it? ")
        available_eggs_left = eggs - 1
        if user_input == "y":
            user_yes = input("Only fried egg are available to cook are you sure? ")
            if user_yes == "y":
                eggs = eggs - 1
                print("You made a fried rice. Yummy!")
                print(f'You have {available_eggs_left} eggs left')

    elif output == "flour":
        print(f'You have {available_flour} flour available!')
        user_input = input("Do you want to use it? ")
        available_flour_left = flour - 1
        if user_input == "y":
            user_yes = input("Only cakes are available to cook are you sure? ")
            if user_yes == "y":
                flour = flour - 1
                print("You made a cake. Yummy!")
                print(f'You have {available_flour_left} flour left')

    elif output == "sugar":
        print(f'You have {available_sugar} sugar available!')
        user_input = input("Do you want to use it? ")
        available_sugar_left = available_sugar - 1
        if user_input == "y":
            user_yes = input("you cant cook with sugar only bro.")

    else:
        print("Invalid ingredient!")
    new_eggs = eggs
    new_flour = flour
    new_sugar = sugar

    return new_eggs, new_flour, new_sugar


def update_stock(new_eggs, new_flour, new_sugar):
   eggs_left =  new_eggs
   flour_left = new_flour
   sugar_left =  new_sugar
   total_items = eggs_left + flour_left + sugar_left
   print(f'The updated kitchen stock has {total_items} total items:')
   print(f'- {eggs_left} eggs')
   print(f'- {flour_left} flour')
   print(f'- {sugar_left} sugar')
   return eggs_left, flour_left, sugar_left

check_kitchen_stock()
available_eggs, available_flour, available_sugar = user_typed()
update_stock(available_eggs, available_flour, available_sugar)
