import hashlib
import time

password = "mango123"
salt = b"fixedsalt"

start = time.time()
hashlib.sha256(salt+password.encode()).hexdigest()
print("sha256 took : ",time.time()-start)

start=time.time()
hashlib.pbkdf2_hmac("sha256",password.encode(),salt,100000)
print("pbkdf2 took : ",time.time()-start)