print("Hello!")
name = input("What is your name?")
role = input("what is your new job title?")
from datetime import datetime
current_hour = datetime.now().hour
greeting = "Good morning" if current_hour < 12 else "Good evening"
print(greeting +" " + name +" , We are happy to have you onboard as a "+ role +")") 


