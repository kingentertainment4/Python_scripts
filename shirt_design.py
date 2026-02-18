"""
Name:Isaackabunga
Date:02/08/2025
problem:Write a function called make_shirt() that accepts a size and the text of a
message that should be printed on the shirt. The function should print a sentence
summarizing the size of the shirt and the message printed on it.
version:1.0
"""
#Define the function name
def make_shirt(shirt_size,shirt_message):
    """
    :param shirt_size:
    :param shirt_message:
    :return:
    display info about the shirt
    """
    print(f'\nThe shirt is a {shirt_size}, with a logo {shirt_message} ')
    # The first call uses positional arguments
    make_shirt('medium','Just Do It')
    #The second function call uses keyword arguments
    make_shirt(shirt_size='medium',shirt_message="Just Do It")