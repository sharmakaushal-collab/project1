cities = ["delhi", "pune", "mumbai","kashmir"]
heroes = ["thor", "captain", "ironman","hulk"]

def print_len(list):
    print(len(list))

def print_list(list):
    for item in list:
        print(item, end=" ")

print_list(cities, heroes)
