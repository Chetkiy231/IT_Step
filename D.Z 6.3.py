my_list = ["хліб", "молоко", "яйця", "сир", "яблука"]
friend_list = ["молоко", "банани", "яйця", "сік", "печиво"]

all_items = my_list + friend_list
unique_items = set(my_list) | set(friend_list)
common_items = set(my_list) & set(friend_list)
only_my_items = set(my_list) - set(friend_list)

print(all_items)
print(unique_items)
print(common_items)
print(only_my_items)