#RANDOM PASSWORD GENERATOR

import random
import string

pass_len = 12
charValues = string.ascii_letters + string.digits + string.punctuation

password = ""
for i in range(pass_len):
    password += random.choice(charValues)

print("your random password is:", password)



    # we can print them in as list
#res ="".join [random.choice(charValues) for i in range(pass_len)]
#print(res)

#"".join = represents to join any string character 