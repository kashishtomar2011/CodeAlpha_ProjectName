# first make a dictionary 
stock_prices = {
    "APPL" : 180,      #Apple
    "TSLA" : 250,      #Tesla
    "GOOG" : 1200,      #Google
    "AMZN" : 2000       #Amazon
}


#input from user 
stock_names = input("Enter the stock names you want to check : ").upper()
quantity = int(input("Enter quantity of stocks you want to buy :"))


#check if the stock name is in the dictionary and calculate total price
if stock_names in stock_prices:
    total_price = stock_prices[stock_names] * quantity
    print(f"the total price for {quantity} stocks of {stock_names} is : {total_price}")
else:
    print("Sorry, we don't have that stock available. ")


#ask user if they want to save the transaction details in a text file    
save_choice = input("Do you want to save this transaction? (yes/no) :").lower()

if save_choice == "yes":
    with open("transactions.txt", "a") as file:
        file.write(f"stock:{stock_names}, quantity:{quantity}, total price:{total_price}\n")
        print("Transaction saved successfully.")
else:
        print("Transaction not saved.")
