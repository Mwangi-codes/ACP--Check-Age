enrolling = input("Do you want to enrol into this class? (Y/N): ").strip().upper()

if enrolling == 'Y':
    print("That is good!") 
    print("We shall now check your age...\n")
    
    age = int(input("Enter the age of the student: "))
    
    if 10 <= age <= 20:
        print("✅ You are allowed to enrol")
    else:
        print("❌ You are not allowed to enrol")
        
elif enrolling == 'N':
    print("Then why are you here?")
    print("Kindly take your leave")
    
else:
    print("Invalid choice. Please enter Y or N.")