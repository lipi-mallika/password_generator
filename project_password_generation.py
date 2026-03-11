import random
letters=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
numbers=['1','2','3','4','5','6','7','8','9']
symbols=['!','@','$','%','^','&','*','(',')']
print('password generator')
n_letters=int(input("how many letters do you many"))
n_numbers=int(input("how many numbers do you many"))
n_symbols=int(input("how many symbols do you many"))
password=""
for i in range(1,n_letters+1):
    char=random.choice(letters)
    password += char
for i in range(1,n_symbols+1):
    char=random.choice(symbols)
    password += char
for i in range(1,n_numbers+1):
    char=random.choice(numbers)
    password += char    
#print(password)    
password1=list(password) 
#print(password1)
#password2=list(password1) 
print(password1)
random.shuffle(password1) 
password2=''.join(password1)
print(password2)    