import time
from func import user_add, user_remove
print("Welcome to the ToDo List!")
time.sleep(.5)

todo_list = []

add_input = input("To add an element, start by typing 'add': ").replace(" ","").strip().lower()
if add_input == 'add':
    user_add(todo_list)
    
    while True:
        add_more = input("Want to add more items? If so, type 'yes', if not, type 'no': ").replace(" ","").strip().lower()
        if add_more == 'yes':
            try: 
                user_add(todo_list)
            except TypeError as e:
                print(e)
        elif add_more == 'no':
            print("Leaving the add page!")
            time.sleep(1.5)
            remove_input = input("To remove an element, start by typing 'remove' (if you don't want to remove anything, press any key): ").replace(" ","").strip().lower()
            if remove_input == 'remove':
                try:
                    user_remove(todo_list)
                    if ValueError == True:
                        continue
                except ValueError:
                    print("The item to remove has to be in the list!")
            else:
                print("Current list: ")
                counter = 0
                for i in todo_list:
                    counter += 1
                    print(f"{counter}. {i}")
                    print("Leaving application")
                break
                
            remove_more = input("Want to remove more items? If so, type 'yes', if not, type 'no': ").replace(" ","").strip().lower()
            if remove_more == 'yes':
                try:
                    user_remove(todo_list)
                    if ValueError == True:
                        continue
                except ValueError:
                    print("The item to remove has to be in the list!")
            else:
                print("Leaving the remove page!")
                time.sleep(1.5)
                break
        else:
            print("Didn't you mean 'yes' or 'no'?")