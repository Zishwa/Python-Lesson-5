BP= int(input("Enter the Buying Price: "))
SP= int(input("Enter the Selling Price: "))                                                                                                                             
if SP > BP:
    print("Profit")
    print("Profit Amount:", SP - BP)
elif SP < BP:
    print("Loss")
    print("Loss Amount:", BP - SP)
else:
    print("No Profit No Loss")
    print("No profit no loss")