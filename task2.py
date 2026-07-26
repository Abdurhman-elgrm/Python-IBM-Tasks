# A=((11,12),[11,12])
#
# print(A[1])

# nav_menu = ["Home", "Products", "About Us", "Contact"]
#
# del(nav_menu[1])
#
# print(nav_menu)

# V={'A','B'}
#
# V.add('C')
#
# print(V)

#
# try:
#     result=10/0
# except ZeroDivisionError:
#     print("Error: Cannot divide by zero")
# print("outside of try and except block")
#

# file1=open('file_name','mode')
#
# file1.name

#
# with open('name','mode') as file1:
#     file_stuff =file1.read()
#     print(file_stuff)
# print(file1.closed)
# print(file_stuff)

import requests
from tensorflow.tools.docs.doc_controls import header

url='https://www.ibm.com/'
r=requests.get(url)

header=r.headers

print(header['Content-Type'])

