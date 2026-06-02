f = open("poem.txt")
content = f.read()
if("krishna" in content):
    print("the word krishna is present")
else:
    print("the word is not there in the content")    
f.close() 