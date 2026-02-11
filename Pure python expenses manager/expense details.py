# the name of the file is expenses.csv
# import csv
expenses_list=[]
transaction_id=0
my_budget=0
total_expenses=0
def add_expense(

):
    expenses={"date":"" , "category":"" , "amount":"" , "description":""}
    expenses["date"]=(input("enter the date of the expense:"))
    expenses["category"]=input("enter the category of the expense:")
    expenses["amount"]=int(input("enter the amount of the expense:"))
    expenses["description"]=input("enter the description of the expense:")
    expenses_list.append(expenses)
    
    


def view_expenses():
    global transaction_id
    for expense in expenses_list:
        transaction_id+=1
        if expense["date"]=="" or expense["category"]=="" or expense["amount"]=="" or expense["description"]=="":
            print(f"you have not filled all the fields for transaction_id:{transaction_id}")
            continue
        print(f"transaction_id:{transaction_id}")
        print(f"date:{expense['date']},category :{expense['category']},amount:{expense['amount']},description:{expense['description']}")
def set_budget():
    amount=int(input("enter the amount of your budget:"))
    return amount

def calculate_total_expenses():
    total=0
    for expense in expenses_list:
        total+=int(expense["amount"])
    return total

#add_expense("2025-07-22","food",100,"dinner")
#add_expense("2025-07-21","food",70,"lunch")

my_budget=set_budget()
#total_expenses=calculate_total_expenses()

#if total_expenses>my_budget:
 #   print("You have exceeded your budget!")
#else:
 #   remaining_budget=my_budget-total_expenses
  #  print("You are within your budget!",remaining_budget)
#fieldnames = ["date", "category", "amount", "description"]
#################save_expenses_to_csv("expenses.xlsx", expenses_list)
def save_expenses_to_csv(file_name, the_list):
    import os
    #print("DEBUG: List contents before saving:", the_list)
    #print("DEBUG: Saving to:", os.path.abspath(file_name))
    with open(file_name, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["date", "category", "amount", "description"])
        for e in the_list:
            
            writer.writerow([e["date"], e["category"], e["amount"], e["description"]])
        f.flush()
   # print("Finished writing file.")
save_expenses_to_csv("expenses.csv", expenses_list)
def load_expenses_from_csv(file_name):
    with open(file_name, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)  # Skip the header row

        for row in reader:
            global expenses_list
            expenses_list.append({"date":row[0],"category":row[1],"amount":row[2],"description":row[3]})
load_expenses_from_csv("expenses.csv")

def main_program():
    
    while True:
        print("1.add expense")
        print("2.view expenses")
        print("3. track budget")
        print("4. save expenses to the file")
        print("5. save expenses and exit")
        #my_budget=set_budget()
        my_choice=input("enter your choice:")
        if my_choice=="1":
            add_expense()
            total_expenses=calculate_total_expenses()
            if total_expenses>my_budget:
                print("You have exceeded your budget!")
            else:
                remaining_budget=my_budget-total_expenses
                print("You are within your budget!",remaining_budget)
            
        elif my_choice=="2":
            view_expenses()
        elif my_choice=="3":
            total_expenses=calculate_total_expenses()
            if total_expenses>my_budget:
                print("You have exceeded your budget!")
            else:
                remaining_budget=my_budget-total_expenses
                print("You are within your budget!",remaining_budget)
        elif my_choice=="4":
            save_expenses_to_csv("expenses.csv",expenses_list)
        elif my_choice=="5":
            save_expenses_to_csv("expenses.csv",expenses_list)
            break
main_program()