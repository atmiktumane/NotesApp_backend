def add(firstName: list | str, lastName: str):
    if(type(firstName) is list):
        firstName.pop(1)

    return firstName + " " + lastName

fname = "akshay"
lname = "kumar"

name = add(fname, lname)
print(name)