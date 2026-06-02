# 1. it is unordered. 
# 2. it is mutable.
# 3. it is indexed.
# 4. Cannot contain duplicate keys.

info = {
    "name": "Eleven",
    "subject" : "python",
    "friends": ["mike", "steve"],
    "age": 21,
    "children": 1,
    "height": 5.9,
    "film": ["stranger",  "things"]
}
print(info)

print(info, type(info))

print((info.keys())) # info.items also used instead of keys

print(info.values())

print(info.items())

print(info["name"])

info.update({"subject": "java", "age": 22})
print(info)

print(info.get("name2")) # prints none

print(info["name2"]) # prints an error
