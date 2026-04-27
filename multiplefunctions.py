class multipleFunctions():
    
    def OddEven():
        number=int(input("Enter a number:"))
        if (number % 2==0):
            print(number,"is Even number")
        else:
            print(number,"is Odd number")
            
    def Elegible():
        gender=input("Your Gender:")
        age=int(input("Your Age:"))
        if (age >= 21 and gender == 'Male'):
            print("ELIGIBLE")
        elif (age >= 18 and gender == 'Female'):
            print("ELIGIBLE")
        else:
            print("NOT ELIGIBLE")

    def Total():
        Subject1=int(input("Subject1"))
        Subject2=int(input("Subject2"))
        Subject3=int(input("Subject3"))
        Subject4=int(input("Subject4"))
        Subject5=int(input("Subject5"))
        Total1=Subject1+Subject2+Subject3+Subject4+Subject5
        print("Total:",Total1)
        
    def Percentage():
        Subject1=int(input("Subject1"))
        Subject2=int(input("Subject2"))
        Subject3=int(input("Subject3"))
        Subject4=int(input("Subject4"))
        Subject5=int(input("Subject5"))
        Percentage1=float(Subject1+Subject2+Subject3+Subject4+Subject5)/5
        print("Percentage:",Percentage1)
    
    def triangle():
        Height=int(input("Height:"))
        Breadth=int(input("Breadth:"))
        print("Area formula: (Height*Breadth)/2 ")
        Area=float((Height*Breadth)/2 )
        print("Area of Triangle",Area)
        Height1=int(input("Height1:"))
        Height2=int(input("Height2:"))
        Breadth=int(input("Breadth:"))
        print("Perimeter formula: Height1+Height2+Breadth")
        Perimeter=Height1+Height2+Breadth
        print("Perimeter of Triangle:",Perimeter)