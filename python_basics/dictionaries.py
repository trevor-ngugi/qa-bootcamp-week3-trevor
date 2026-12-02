# create dict
person = {
    "first_name": "John",
    "last_name": "Doe",
    "age": 30,
}
#use constructor
person2 = dict(first_name="trevor", last_name="ngugi")

print(person['first_name'])
print(person.get('last_name'))

#add new key-value pair
person['phone']='555-555-5555'

#get keys
print(person.keys())

#get dict items
print(person.items())

person3=person.copy()
person3['city']='Nairobi'

#remove an item
del(person['age'])
person.pop('phone')

#clear
person.clear()
print(person)

#get lemgth
print(len(person2))

#list of dict
people=[
    {"name": "John", "age": 30},
    {"name": "Jane", "age": 25},
]

print(people[0]['name'])

print(person, type(person))
print(person2, type(person2))
print(person3)