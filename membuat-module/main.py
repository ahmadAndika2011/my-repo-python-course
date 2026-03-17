# import module from file math.py

# First Way to call
# from mathimatics import (div, mul, filtered)
# print(div(30, 15, 3))  # We have (0.6666666666666666), because we division thirty to fiften and last division result of thirty and fiften and the end result is (0.6666666666666666)
# print(mul(30, 15, 3)) # We have (1350), because thirty multiply fiften equals four hundred fifty and last multiply four hundred fifti with three and the end result is one thousand three hundred fifty
# print(filtered) # Output is ["user1", "user2", "user3"], because we only takes value with ends characters is "1", "2" , and "3"

# Second Way to call
# from mathimatics import *
# print(div(30, 15, 3))  # We have (0.6666666666666666), because we division thirty to fiften and last division result of thirty and fiften and the end result is (0.6666666666666666)
# print(mul(30, 15, 3)) # We have (1350), because thirty multiply fiften equals four hundred fifty and last multiply four hundred fifti with three and the end result is one thousand three hundred fifty
# print(filtered) # Output is ["user1", "user2", "user3"], because we only takes value with ends characters is "1", "2" , and "3"

# Three Way to call
from mathimatics import (div as divisions, mul as multiply, filtered as filter_data)
print(divisions(10, 2)) # Output is five because ten division two equals five
print(multiply(10, 2)) # output is twenty, because ten multiply two is twenty
print(filter_data) # Output is ['user1', 'user2', 'user3'], because we only take value with ends charactes with "1", "2", and "3"
