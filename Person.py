"""
Name:isaackabunga
Date:12/08/2026
version:1.0
problem: The problem returns a dictionary of a person
"""
def build_person(first_name,last_name,age=None):
    """Build a dictionary of a person
    """
    person={'first':first_name,'last':last_name}
    if age:
        person['age']=age
    return person


footballer = build_person('bukayo','saka',age=24)
print(footballer)