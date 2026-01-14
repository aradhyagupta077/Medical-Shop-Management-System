#Medical Shop Management System
import mysql.connector as sqltor

print("""
------------------------------------
Welcome To Shri Sai Medical Agencies
------------------------------------
""")

mycon = sqltor.connect(host = "localhost", user = "root", passwd = "aclm@077", charset = "utf8")
cur = mycon.cursor()
cur.execute("create database if not exists Medical_Shop")
cur.execute("Use Medical_Shop")
cur.execute("create table if not exists Login(Username varchar(30) not null, Password varchar(30) not null)")
cur.execute("create table if not exists Stock(Product_Code int primary key, Product_Name varchar(30) not null, Purchase_Amount int not null, Quantity int)")
cur.execute("create table if not exists Sales(Product_Code int not null, Product_Name varchar(30) not null, Sales_Amount int not null, Quantity int, Amount int)")
mycon.commit()

a = 0
for i in cur:
    a+=1
if a == 0:
    cur.execute("insert into login values('Aradhya', 'aclm@077')")

while True:
    print("""
          1. Admin
          2. Customer
          3. Exit
          """)
    b = int(input("Enter your choice:"))
    
#Admin    
    if b == 1:
        user = input("Enter Username:")
        passw = input("Enter Password:")
        if user == "Aradhya" and passw == "aclm@077":
            e = "y"
            while e == "y" or e == "Y":
                print()
                print("Welcome To Admin!")
                print("""
            1. Add New Item
            2. Update Price
            3. Delete Item
            4. Display All Items
            5. Log Out
                      """)
                c = int(input("Enter your choice:"))
                if c == 1:
                    h = "y"
                    while h == "y" or h == "Y":
                        pcode = int(input("Enter Product_Code:"))
                        pname = input("Enter Product Name:")
                        pamount = int(input("Enter Purchase Amount:"))
                        pquantity = int(input("Enter Quantity:"))
                        d = "insert into Stock Values({},'{}', {}, {})".format(pcode, pname, pamount, pquantity)
                        cur.execute(d)
                        mycon.commit()
                        print("Item Successfully Inserted")
                        h = input("Do you want to enter more records?(y/n):")
                        if h == "n" or h == "N":
                            e = input("Do you want to be in admin?(y/n):")
                elif c == 2:
                    h = "y"
                    while h == "y" or h == "Y":
                        pcode = int(input("Enter product code:"))
                        namount = int(input("Enter new price:"))
                        d = "Update Stock set Purchase_Amount = {} where Product_Code = {}".format(namount, pcode)
                        cur.execute(d)
                        mycon.commit()
                        print("Record Successfully Updated!")
                        h = input("Do you want to update more records?(y/n):")
                        if h == "n" or h == "N":
                            e = input("Do you want to be in admin?(y/n):")
                elif c == 3:
                    h = "y"
                    while h == "y" or h == "Y":
                        pcode = int(input("Enter product code:"))
                        d = "Delete from Stock where Product_Code = {}".format(pcode)
                        cur.execute(d)
                        mycon.commit()
                        print("Record Successfully Deleted!")
                        h = input("Do you want to delete more records?(y/n):")
                        if h == "n" or h == "N":
                            e = input("Do you want to be in admin?(y/n):")
                elif c == 4:
                    h = "y"
                    while h == "y" or h == "Y":
                        d = "Select * from Stock"
                        cur.execute(d)
                        print("Product_Code || Product_Name || Purchase_Amount || Quantity")
                        for i in cur:
                            pcode,pname,pamount,quantity=i
                            print(f"{pcode} || {pname} || {pamount} || {quantity}")
                        h = input("Do you want to display again?(y/n):")
                        if h == "n" or h == "N":
                            e = input("Do you want to be in admin?(y/n):")
                elif c == 5:
                    e = "n"
                else:
                    print("Wrong input!!!")
                    e = "y"
                
        elif user != "Aradhya" or passw != "aclm@077":
            print("Wrong Username Or Password!!!")
            break
        else:
            break

#Customer
    elif b == 2:
        e = "y"
        while e == "y" or e == "Y":
            print()
            print("Welcome Customer!")
            print("""
        1. Purchase Cart
        2. View Stock
        3. Back
                  """)
            c = int(input("Enter your choice:"))
            if c == 1:
                h = "y"
                camount = 0
                while h == "y" or h == "Y":
                    pname = input("Enter Product name:")
                    pcode = int(input("Enter Product Code:"))
                    quantity = int(input("Enter quantity:"))
                    psale = int(input("Enter price:"))
                    j = "select quantity from stock where Product_Code = {}".format(pcode)
                    cur.execute(j)
                    l = cur.fetchall()
                    for i in l:
                        for m in i:
                            k = int(m)
                    if k>=quantity:
                        d = "insert into Sales values({}, '{}', {}, {}, {})".format(pcode, pname, psale, quantity, camount)
                        cur.execute(d)
                        mycon.commit()
                        camount += quantity*psale
                        g = "update Stock set quantity = quantity - {} where Product_code = {}".format(quantity, pcode)
                        cur.execute(g)
                        mycon.commit()
                        print("Order Successful!")  
                        h = input("Do you want to order more?(y/n):")
                        if h == "n" or h == "N":
                            print("Your payable amount is", camount, "Rupees.")
                            e = input("Do you want to be in customer section?(y/n):")
                    else:
                        print("Sorry, we are out of Stock!!")
                        print("Order Failed!")  
                        h = input("Do you want to order more?(y/n):")
                        if h == "n" or h == "N":
                            print("Your payable amount is", camount, "Rupees.")
                            e = input("Do you want to be in customer section?(y/n):")
            elif c == 2:
                h = "y"
                while h == "y" or h == "Y":
                    d = "Select * from Stock"
                    cur.execute(d)
                    print("Product_Code || Product_Name || Purchase_Amount || Quantity")
                    for i in cur:
                        pcode,pname,pamount,quantity=i
                        print(f"{pcode} || {pname} || {pamount} || {quantity}")
                    h = input("Do you want to display again?(y/n):")
                    if h == "n" or h == "N":
                        e = input("Do you want to be in customer section?(y/n):")         
            elif c == 3:
                e = "n"
            else:
                print("Wrong input!!!")
                e = "y"

#Exit
    elif b == 3:
        break