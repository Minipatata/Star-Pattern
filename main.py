#Write a Python program for printing the stars in a pattern using Nested for loop.
num_stars=int(input("Please enter the number of rows of stars you want"))
for i in range(1,num_stars+1):
    for s in range(1,i+1):
        print("*",end="")
    print()