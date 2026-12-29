print("=====Billing System=====")
Name = input("Name:")
NumberofProducts = int(input("How many products?: "))
Grand_Total = 0
for i in range(NumberofProducts):
    Product = input("Product: ")
    Price = float(input("Price: "))
    Quantity = int(input("Quantity:"))

    print("Name: ",Name)
    print("Product: ",Product)
    print("Price:  ₹",Price)
    print("Quantity:  ",Quantity)
    Total = Price * Quantity
    print(f"Total =  ₹{Total:.2f}")
    Grand_Total += Total
    print(f"Product {i+1}")
    









print(f"Grand_Total = ₹{Grand_Total: .2f} ")
