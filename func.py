import time

def user_add(todo_list):
        try:
            user_add_input = input("Add item: ")
            todo_list.append(user_add_input)
            time.sleep(1)
            print("Current list: ")
            counter = 0
            for i in todo_list:
                counter += 1
                print(f"{counter}. {i}")
        except TypeError as e:
            return e
        
      
def user_remove(todo_list):
        try:
            user_rem_input = input("Remove item: ") 
            todo_list.remove(user_rem_input)
            time.sleep(1)
            print("Current list: ")
            counter = 0
            for i in todo_list:
                counter += 1
                print(f"{counter}. {i}")
        except TypeError as e:
            return e