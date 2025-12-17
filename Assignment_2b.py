#TAKING INPUT OF THE RANGE FROM USER.
print("A range is defined by =[a,b]")
start=int(input("Enter the value of a: "))
end=int(input("Enter a the value of b : "))
#using for loop for  sum up  numbers in the range  1 to 50.
total=0
for i in range(start,end+1):
    total=total+i
print(f"The sum of the numbers from {start} to {end} is:{total}")












