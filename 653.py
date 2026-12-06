def has_common_element(list1, list2):
    return bool(set(list1) & set(list2))

list1 = input("enter first list: ").split()
list2 = input("enter second list: ").split()

result = has_common_element(list1, list2)
print(result)
