Customer_Name = input("Enter Customer Name: ")
Contact_No = input("Enter Customer Number: ")
Address = input("Enter Customer Address: ")

P1_Name = input("Enter Product 1 Name: ")
P1_Price = float(input("Enter Price: "))
P1_Qty = int(input("Enter Quantity: "))
P1_Amount = P1_Price * P1_Qty

P2_Name = input("Enter Product 2 Name: ")
P2_Price = float(input("Enter Price: "))
P2_Qty = int(input("Enter Quantity: "))
P2_Amount = P2_Price * P2_Qty

P3_Name = input("Enter Product 3 Name: ")
P3_Price = float(input("Enter Price: "))
P3_Qty = int(input("Enter Quantity: "))
P3_Amount = P3_Price * P3_Qty

Discount = float(input("Enter Discount: "))

Subtotal = P1_Amount + P2_Amount + P3_Amount
Discount_Amount = Subtotal * (Discount / 100)
Total_Amount = Subtotal - Discount_Amount

print("==========STORE RECEIPT==========")
print("name:", Customer_Name)
print("number:", Contact_No)
print("address:", Address)
print("==============================")
print("product:", P1_Name)
print("price:", int(P1_Price))
print("Quantity:", P1_Qty)
print("==============================")
print("product:", P2_Name)
print("price:", int(P2_Price))
print("Quantity:", P2_Qty)
print("==============================")
print("product:", P3_Name)
print("price:", int(P3_Price))
print("Quantity:", P3_Qty)
print("==============================")
print("subtotal:", int(Subtotal))
print("total:", int(Total_Amount))
print("==============================")
