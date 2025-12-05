x = int(input("enter a string"))
t = x
r = 0
while x !=0:
    l = x%10
    r = r*10 + l
    x = x//10
    print(r)
if t == r:
    print("palindrome")
else:
    print("not palindrome")
