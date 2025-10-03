from module1 import list

new_list = list.copy()

def update(original_list, new_items):
    updated_list = original_list.append(new_items)
    return updated_list

updated = update(new_list, "orange")
print(updated)

def multiple_values():
    return 1, 2, 3, 4

returned_values = multiple_values()
