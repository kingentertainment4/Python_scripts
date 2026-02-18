"""
Name:isaackabunga
Date:12/08/2025
version:1.0
"""
def name_format(first_name,last_name):
    """
    return fullname when a user enters values
    :param first_name:
    :param last_name:
    :return:
    """
    full_name=f'{first_name} {last_name}'
    return full_name.title()
while True:
    print(f'\n Please enter your name:')
    print("(Enter 'q' at anytime to quit)")
    f_name=input("first name: ")
    if f_name =='q':
        break
    l_name=input("last name: ")
    if l_name=='q':
        break
    get_name=name_format(f_name,l_name)
    print(f'Hello,{get_name}')