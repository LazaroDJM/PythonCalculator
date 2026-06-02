

def Calculator(n1,n2,c):
    value = float()
    match c:
        case '+':
            value = n1+n2
        case '-':
            value = n1 - n2
        case '/':
            ''' if can't divide the numbers'''
            value = n1 / n2
        case '*':
            value = n1*n2
        case '%':
            value = n1 % n2
        
        
            
    return value

userinput_invaild = True
listoperators = ['+','-','/','*','%']

while userinput_invaild:
    
    num1 = input(f'Enter the first number ')
    # documentation 
    if num1.find('.'):
        index = num1.find('.')
        numC1 = num1[:index] + num1[index+1:]
   
    if numC1.isdigit():
        
        operator = input(f'Enter the either of this operators + , - , / , *, % ')
        
        if operator in listoperators:
            num2= input(f'Enter the second number ')
            if num1.find('.'):
                index = num2.find('.')
                numC2 = num2[:index] + num2[index+1:]
              
            if numC2.isdigit():
                userinput_invaild = False
            else:
                print(f'error incorrect input {num2} please resummit your values:')
                numC2 = ''
        else:
            print(f'error incorrect input {operator} please resummit your values:')
    else:
        print(f'error incorrect input {num1} please resummit your values:')
        numC1 = ''
            
num1 = float(num1)
num2 = float(num2)
print(f'Your calulated value: {Calculator(num1,num2,operator)}')