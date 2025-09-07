def calculate_math(a,b,operator="+"):
    if operator=='+':
        return a+b
    elif operator=='-':
        return a-b
    elif operator=='*':
        return a*b
    elif operator=='/':
        return a/b
    else:
        print("invalid")

a=int(input("enter a:"))
b=int(input("enter b:"))
operator=(input("enter an operator:"))
if operator.strip() == "":
    operator = "+"

total=calculate_math(a,b,operator)
print(total)