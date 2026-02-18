"""
Name:Isaackabunga
Date:02/08/2025
version:1.0
Problem:The function calls three name with middle name set to default
"""
from re import fullmatch


def get_formatted_name(first_name,last_name,middle_name =''):
    """
    describe firstname,middlename and lastname
    :param first_name:
    :param last_name:
    :param middle_name:
    :return:
    """
    if middle_name:
        full_name = '{first_name} {middle_name} {last_name}'
    else:
        full_name = f'{first_name} {last_name}'
        return full_name.title()
    footballer = get_formatted_name('bu kayo','saka')
    print(footballer)