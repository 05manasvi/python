#replace the vowels to z 
s=input("enter the string:")
vowels="aeiouAEIOU"
for i in s:
    if i in vowels:
        s=s.replace(i,"z")
print("the string after replacing the vowels to z is:",s)


#create a list of numbers and strings  accept the vaules from users separate the list from the maximum number display the names in a decending order .