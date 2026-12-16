# słownik
# gdy nie ma klucza -> KeyError
# __missing__ - wykonywana gdy nie ma klucza

class DefaultDict(dict):

    def __missing__(self, key):
        return "default"


d1 = DefaultDict()
print(type(d1))  # <class '__main__.DefaultDict'>
print(d1)  # {} - pusty słownik
print(d1['name'])  # default

d2 = {}


# print(d2['name'])  # KeyError: 'name'


# słownik w którym, gdy nie ma klucza, tworzy taki klucz z wartością domyślną
class AutoDict(dict):
    def __missing__(self, key):
        self[key] = 0
        return key


a1 = AutoDict()
print(a1)
print(a1['name'])
# {}
# name
print(a1)  # {'name': 0}


# zawsze klucze były małą literą
class CaseInsensitiveDict(dict):
    def __missing__(self, key):
        if isinstance(key, str):
            return self.get(key.lower())
        return key


c1 = CaseInsensitiveDict()
c1['name'] = "Radek"
print(c1['Name'])  # Radek

print(c1['age'])  # None

print(c1[1])  # 1
