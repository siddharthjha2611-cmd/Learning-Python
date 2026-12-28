# Rule: and pehli falsy value return karta hai. Agar koi falsy value nahi mili, toh last value return karta hai.
print(10 and 20)  #output 20 hoga kyuki 10 false ni h
print(0 and 20)   #output hoga 0 kyuki 0 false h
print(10 and 0)
print(10 and 20 and 0) #output 0

#Rule: or pehli truthy value return karta hai. Agar koi truthy value nahi mili, toh last value return karta hai.
print(10 or 0)   #output 10 hai
print(0 or 10)