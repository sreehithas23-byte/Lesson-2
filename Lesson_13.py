a = input("Have you closed every program? (yes/no): ")
b = input("Have you saved your work? (yes/no): ")
c = input("Have you backed up your files? (yes/no): ")
d = input("Do you want to shut down your computer? (yes/no): ")

if a.lower() == "yes" and b.lower() == "yes" and c.lower() == "yes" and d.lower() == "yes":
    print("Shutting down the computer...")
elif a.lower() == "no":
    print("Please close all programs before shutting down \nAborting Shutdown.")
elif b.lower() == "no":
    print("Please save your work before shutting down \nAborting Shutdown.")
elif c.lower() == "no":
    print("Please back up your files before shutting down \nAborting Shutdown.")    
else:
    print("Shutdown canceled.") 

