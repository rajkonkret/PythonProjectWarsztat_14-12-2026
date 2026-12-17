import pickle

from kl_dataclass import Person

# rb
with open('dane.pckl', 'rb') as file:
    p = pickle.load(file)

print(50 * "-")
print(p)
print(type(p))  # <class 'list'>

for person in p:
    person.greets()
# My name is: Jan
# My name is: Maciek
