# Arrow pattern using if-else and for loop

n = 5  # Maximum number of stars

for i in range(1, n * 2):
    if i <= n:
        # Ascending part: print i stars
        print("*" * i)
    else:
        # Descending part: print (n * 2 - i) stars
        print("*" * (n * 2 - i))
