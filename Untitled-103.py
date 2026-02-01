n= int(input("enter number of consumers:"))
total_collection=0

for i in range (1, n+1):
    units=int (input(f"enter units consumed by consumer {i}:"))
    if units <= 100:
        bill=units*2
    elif units <= 300:
        bill=units*3
    elif units > 300:
        bill=units*5
    print (f"bill for the customer {i}: {bill} ")
    total_collection += bill

    print(f"total electricity bill collection: {total_collection}")