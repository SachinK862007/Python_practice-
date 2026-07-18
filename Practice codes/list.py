# Repeated Menu-Driven List Operations Program 
#my_list = [] 
#while True: 
#        print("\n===== LIST OPERATIONS MENU =====") 
#        print("1. Append an element") 
#        print("2. Insert an element") 
#        print("3. Remove an element") 
#        print("4. Display length of list") 
#        print("5. Pop an element") 
#        print("6. Clear the list") 
#        print("7. Display the list") 
#        print("8. Exit") 
#try:
#        choice = int(input("Enter your choice (1-8): "))
#    except ValueError:
#        print("Please enter a valid number!")
#        continue  
#if choice == 1: 
#        element = input("Enter element to append: ") 
#        my_list.append(element) 
#        print("Updated List:", my_list) 
#elif choice == 2: 
#        element = input("Enter element to insert: ") 
#        position = int(input("Enter position (index): ")) 
#        if 0 <= position <= len(my_list): 
#                my_list.insert(position, element) 
#                print("Updated List:", my_list) 
#        else: 
#                print("Invalid position!") 
# 
#elif choice == 3: 
#        element = input("Enter element to remove: ") 
#        if element in my_list: 
#                my_list.remove(element) 
#                print("Updated List:", my_list) 
#        else: 
#                print("Element not found!") 
# 
#elif choice == 4: 
#        print("Length of the list:", len(my_list)) 
# 
#elif choice == 5: 
#        if my_list: 
#                popped = my_list.pop() 
#                print("Popped element:", popped) 
#                print("Updated List:", my_list) 
#        else: 
#                print("List is empty!") 
# 
#elif choice == 6: 
#        my_list.clear() 
#        print("List cleared successfully!") 
# 
#elif choice == 7: 
#        print("Current List:", my_list) 
# 
#elif choice == 8: 
#        print("Exiting program...") 
#        break   # Menu stops only here 
# 
#else: 
#        print("Invalid choice! Please select between 1 and 8.") 

my_list = []

while True:
    print("\n===== LIST OPERATIONS MENU =====")
    print("1. Append an element")
    print("2. Insert an element")
    print("3. Remove an element")
    print("4. Display length of list")
    print("5. Pop an element")
    print("6. Clear the list")
    print("7. Display the list")
    print("8. Exit")

    try:
        choice = int(input("Enter your choice (1-8): "))
    except ValueError:
        print("Please enter a valid number!")
        continue

    if choice == 1:
        element = input("Enter element to append: ")
        my_list.append(element)
        print("Updated List:", my_list)

    elif choice == 2:
        element = input("Enter element to insert: ")
        position = int(input("Enter position (index): "))
        if 0 <= position <= len(my_list):
            my_list.insert(position, element)
            print("Updated List:", my_list)
        else:
            print("Invalid position!")

    elif choice == 3:
        element = input("Enter element to remove: ")
        if element in my_list:
            my_list.remove(element)
            print("Updated List:", my_list)
        else:
            print("Element not found!")

    elif choice == 4:
        print("Length of the list:", len(my_list))

    elif choice == 5:
        if my_list:
            popped = my_list.pop()
            print("Popped element:", popped)
            print("Updated List:", my_list)
        else:
            print("List is empty!")

    elif choice == 6:
        my_list.clear()
        print("List cleared successfully!")

    elif choice == 7:
        print("Current List:", my_list)

    elif choice == 8:
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please select between 1 and 8.")