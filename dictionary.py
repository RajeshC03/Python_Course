# # Dictionary

# my_dict={
#     "name" : "Rajesh",
#     "age" : 25,
#     "place" : "Udupi",
#     "Occupation" : "Software Engineer"
# }

# # print(my_dict)

# # print("name is: ",my_dict["name"])

# # print("Fetching keys")

# # keys = my_dict.keys()

# # for key in keys:
# #     print(key)

# place = my_dict.pop("place")

# print("deleted place is: ",place)

# print(my_dict)

# another_dict = {place : "Udupi", "state" : "Karnataka"}


# my_dict.update(another_dict)

# print("Updated dictionary is: ",my_dict)


items = [{"name":"Rajesh","age":25},{"name":"Majesh","age":26},{"name":"Rakesh","age":29}]


print(f"Totals age of {len(items)} people is: {items[0]['age'] + items[1]['age']+items[2]['age']}")