"""
Mini Project: Simple Console Calculator (Beginner Friendly)

Features:
 1.Class based Calculator
 2.Basic Operations: Addition, Subtraction, Multiplication, Division
 3.Loop for continuous calculations until user decides to exit
 4.History stored in a list for review
 5.Save and load history using a text file
 6.Simple error handling for invalid inputs and division by zero
"""

HISTORY_FILE = "calculator_history.txt"

class Calculator:
    def __init__(self):
        self.history = self.load_history()
    
    def load_history(self):
        data =[]
        try:
            with open(HISTORY_FILE,"r") as f:
                for line in f:
                    line=line.strip()
                    if line:
                        data.append(line)
        except FileNotFoundError:
            pass
        return data
        
    def save_history(self):    # in this we are not creating the new list we are appending the new history to the saved history list
        with open(HISTORY_FILE,"w") as f:
            for item in self.history:
                f.write(item + "\n")
        
    def get_number(self,message):
        while True:
            value=input(message)
            try:
                return float(value)
                
            except:
                print("Enter the valid number !")

            
        
    def add(self,a,b):       #Function to take input from user (Adding)
        return a + b
    def subtract(self,a,b):       #Function to take input from user (Subtracting)
        return a - b
    def multiply(self,a,b):       #Function to take input from user (Multiplying)     
        return a * b
    def divide(self,a,b):       #Function to take input from user (Dividing and using error handling)
        try:
            return a/b
        except ZeroDivisionError:
            print("Cannot divide by zero! ")
            return None
    def calculate(self,choice):
        a=self.get_number("Enter the first number: ")
        b=self.get_number("Enter the second number:")
        if choice == "1":
            result= self.add(a,b)
            op="+"
        elif  choice == "2":
            result= self.subtract(a,b)
            op="-"
        elif choice == "3":
            result= self.multiply(a,b)
            op="*"
        elif choice == "4":
            result= self.divide(a,b)
            op="/"
        else:
            return
        if result is not None:
            record = f"{a} {op} {b} = {result}" # substituting the values of a,b,op and result in the record variable
            print("Result: " ,result)
            self.history.append(record)  # appending the record to the history list




    def show_history(self):   #check the self.history
        if not self.history:   # first time it will display 
            print("No calculation history: ")
            return
        print("\nPrevious calculations: ") #when have some history it will display the history of calculations
        for item in self.history:
            print(item)
        
        pass
def main():
    calc=Calculator()

    while True:
        print("\nSimple Calculator")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Show History")
        print("6. Exit")

        choice = input("Choose an option: (1-6)")
        if choice in ["1" ,"2","3","4"]:
            calc.calculate(choice)
        elif choice == "5":
            calc.show_history()
        elif choice == "6":
            calc.save_history()
            print("Goodbye!  History Saved.")
            break
        else:
            print("Please choose a valid option(1-6).")
        
if __name__ =="__main__":
    main()
