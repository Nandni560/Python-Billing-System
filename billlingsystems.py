print("=====Billing System=====")
Name = input("Name:")
NumberofProducts = int(input("How many products?: "))
while NumberofProducts <= 0:
    NumberofProducts = int(input("Enter a positive number of Products:"))
Grand_Total = 0
Products = []
Prices = []
Quantities = []

for i in range (NumberofProducts):
    Product_name = input("Product: ")

    Price = float(input("Price:"))
    while Price <= 0:
        Price =float(input("Enter a POSITIVE price:"))

    Quantity = int(input("Quantity:"))
    while Quantity <= 0:
        Quantity = int(input("Enter a POSITIVE quantity:"))

    Products.append(Product_name)
    Prices.append(Price)
    Quantities.append(Quantity)

    print("Name: ",Name)
    print("Product: ",Product_name)
    print("Price:  ₹",Price)
    print("Quantity:  ",Quantity)
    Total = Price * Quantity
    print(f"Total =  ₹{Total:.2f}")
    Grand_Total += Total
    print(f"Product {i+1}")
print(f"Grand_Total = ₹{Grand_Total: .2f} ")
Discount = (Grand_Total * 10)/100
Final_amount = Grand_Total - Discount

print(f"Discount: ₹{Discount:.2f}")
print(f"Final Amount: ₹{Final_amount:.2f}")
GST = (18 * Final_amount)/100
print(f"GST (18%): ₹{GST:.2f}")
Tax_added = GST + Final_amount
print(f"Final Payable amount: ₹{Tax_added:.2f}")









