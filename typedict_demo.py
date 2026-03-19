from typing import TypedDict

class Person(TypedDict):
    name:str
    age:int

new_person: Person = {'name':'Nida', 'age': 22}

print (new_person)