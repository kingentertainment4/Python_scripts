"""
Name:isaackabunga
Date:02/08/2025
version:1.0
problem:The Function should accept the name of the city and country
"""
#Define the function/parameters
def describe_city(city,country="UK"):
    """
    describe default parameter
    :param city:
    :param country:
    :return:
    """
    print(f'\n My favorite place to visit is{city},{country}')
    describe_city('kampala','Uganda')
    describe_city('London')
    describe_city(city="sydney",country="Australia")