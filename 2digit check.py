
for num in range(10,100):
    for i in range(2, int(num)+1):
        if (num % i)==0:
            break
        else:
            print(num, "is a prime number")
            break



