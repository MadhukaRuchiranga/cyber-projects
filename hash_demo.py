import hashlib
import os

password="mango123"
salt=os.urandom(16)

hashed=hashlib.sha256(salt+password.encode()).hexdigest()
print(hashed)

common =["12345","password","qwerty","mango123","letmein"]

for guess in common:
    if hashlib.sha256(salt+guess.encode()).hexdigest()==hashed:
        print("Cracked...! The password is : ",guess)