def shutdown(command):
    if command == "yes":
        print("Shutting down...")
    elif command == "no":
        print("Abort shutdown.")
    else:
        print("Sorry, invalid input.")


user_input = input("Do you want to shut down? (yes/no): ")
shutdown(user_input)