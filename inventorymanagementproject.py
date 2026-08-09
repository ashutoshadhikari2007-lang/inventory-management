class product():
    def __init__(self,productid,name,category,price,qunatity):
        self.productid=productid
        self.name=name
        self.category=category
        self.price=price
        self.qunatity=qunatity

    def displaydetails(self):
        print("the product id is: ",self.productid)
        print("the product name is: ",self.name)
        print("the product category is: ",self.category)
        print("the product price is: ",self.price)
        print("the product qunatity  is: ",self.qunatity)

    def updateprice(self):
        price=int(input("enter the updated price: "))
        if price==self.price:
            print("the updated price is same as previous price")
        else:
            self.price=price
        print("price updated succesfully")

    def updatecategory(self):
        cat=str(input("enter the product category: "))
        if cat==self.category:
            print("same category as before")
        else:
            self.category=cat
        print("category updated succesfully")

    def checkstock(self):
        id=int(input("enter the prodcut id: "))
        if self.productid==id:
           if self.qunatity <=0:
               print("the product is out of stock")
           else:
               print("there is stock of this product")
        else:
            print("the product id didnt matched")

    def addstock(self):
            add=int(input("enter your added stock: "))
            if add <=0:
                print("invalid number")
            else:
                self.qunatity=self.qunatity+add
                print("added successfully")
                return
            print("cannot add")

    def removestock(self):
            remove=int(input("enter the stock number: "))
            if remove <=0 or remove>self.qunatity:
                    print("invalid option ")
            else:
                self.qunatity=self.qunatity-remove
                print("removed successfully")

class Inventory:
    def __init__(self):
        self.product=[]

    def addproduct(self):
        pro=int(input("enter the product id: "))
        for x in self.product:
            if x.productid==pro:
                print("the product is already added")
                return
        
        name=str(input("enter the product name: "))
        price=int(input("enter the product price: "))
        quantity=int(input("enter the product qunatity: "))
        category=str(input("enter the category of this product: "))
        newproduct=product(pro,name,category,price,quantity)
        self.product.append(newproduct)

    def displayproduct(self):
        id=int(input("enter the product id: "))
        for x in self.product:
            if x.productid==id:
                print("the product name is: ",x.name)
                print("the product category is: ",x.category)
                print("the product price is: ",x.price)
                print("the product qunatity  is: ",x.qunatity)
                return
            
        print("invalid product id")

    def searchproduct(self):
        id=int(input("enter the product id: "))
        for x in self.product:
            if x.productid==id:
                print("product found")
                x.displaydetails()
                return
        print("not found")

    def removeproduct(self):
        id=int(input("enter the product id: "))
        for x in self.product:
            if x.productid==id:
                self.product.remove(x)
                print("removed successfully")
                return
        print("cannot remove")

    def restockproduct(self):
            id=int(input("enter the product id: "))
            for x in self.product:
               if x.productid==id:
                x.addstock()
                return
            print("product not found")

    def sellproduct(self):
            id=int(input("enter the product id: "))
            for x in self.product:
                if x.productid==id:
                    x.removestock()
                    return
            print("product not found")

    def lowstockproduct(self):
        lowstocknumber=int(input("enter the lowstock number: "))
        found=False

        for x in self.product:
            if x.qunatity<=lowstocknumber:       
                found=True
                x.displaydetails()              

        if found==False:                         
            print("above the limit")

    def outofstockproduct(self):
            Found=False
            for x in self.product:
                if x.qunatity<=0:
                    Found=True
                    x.displaydetails()
            if Found==False:
                print("not in the limit")

    def updateproduct(self):
            id =int(input("enter the id: "))
            found=False
            for x in self.product:
                if x.productid==id:
                    found=True
                    print("1.update price")
                    print("2.update category")
                    print("3.update both")
                    print("4.cancel")
                    choice=int(input("enter your choice: "))
                    if choice==1:
                        x.updateprice()
                    elif choice==2:
                        x.updatecategory()
                    elif choice==3:
                        x.updateprice()
                        x.updatecategory()
                    elif choice==4:
                        print("canceled")
                    
                    return
                
            if found==False:
                    print("the id do not matched")

class stockmanagement:
    def __init__(self,productid,name,category,price,qunatity):
        self.productid=productid
        self.name=name
        self.category=category
        self.price=price
        self.qunatity=qunatity



Invent=Inventory()
while True:
    print("1.Add product")
    print("2.Display product")
    print("3.Search product")
    print("4.Remove product")
    print("5.update product")
    print("6.Restock product")
    print("7.Sell product")
    print("8.lowstock product")
    print("9.out of stock product")
    print("10.Exit")
    choice=int(input("enter your choice name: "))
    if choice==1:
        Invent.addproduct()
    elif choice==2:
        Invent.displayproduct()
    elif choice==3:
        Invent.searchproduct()
    elif choice==4:
        Invent.removeproduct()
    elif choice==5:
        Invent.updateproduct()
    elif choice==6:
        Invent.restockproduct()
    elif choice==7:
        Invent.sellproduct()
    elif choice==8:
        Invent.lowstockproduct()
    elif choice==9:
        Invent.outofstockproduct()
    elif choice==10:
        print("thanks for choosing us :) ")
        break
    else:
        print("invalid option pressed")

        





        
               