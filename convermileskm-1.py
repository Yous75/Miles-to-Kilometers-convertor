dmiles: float = None
dkm: float = None
x = None
while x != 0 :
    print("Enter the distance in miles")
    dmiles = float(input())
    dkm = dmiles * 1.60934
    print("The distance in kilometers is ", dkm)
    print("Enter 0 if you want to exit the program, else enter any other number to continue")
    x = int(input())
print("Program ended , Thank you for using it , see you soon!")    

