
CAMERA = 1 
MICROPHONE = 2
STORAGE = 3 
approved_apps = ["coding app", "math app", "reading app", "science app"]
restricted_apps = ["gaming app", "shopping app", "social media app"]
requested_app = input("Enter the app you want to access: ")  
print("\n--- Identity Operator Check ---")
student_age = 11   
print("\n--- Membership Operator Check ---")
print("\n--- App Permission Settings ---")
student_permissions = 0
print("Permission bits:", bin(student_permissions))
print("\n--- Bit Shift Demonstration ---")
print("Camera bit:", bin(CAMERA))
print("Storage bit:", bin(STORAGE))
print("\n--- Final Access Result ---")