# Simple Python Application

from datetime import datetime

def main():
    print("👋 Hello! Welcome to my simple Python app.")
    
    # Get user details
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    
    # Calculate year when user will turn 100
    current_year = datetime.now().year
    year_100 = current_year + (100 - age)
    
    print(f"\nHi {name}, you will turn 100 years old in the year {year_100} 🎉")

if __name__ == "__main__":
    main()
