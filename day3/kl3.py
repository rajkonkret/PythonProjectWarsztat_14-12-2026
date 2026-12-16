class ContactList(list['Contact']):

    def search(self, name):
        matching_conntact = []
        for c in self:
            if name.casefold().strip() in c.name.casefold().strip():
                matching_conntact.append(c)
        return matching_conntact


class Contact:
    """
    Klasa Contact
    """
    # all_contacts = []  # lista wspólna dla wszystkich obiektów klasy
    all_contacts = ContactList()  # lista wspólna dla wszystkich obiektów klasy
    x = "Test"

    def __init__(self, name, email):
        """

        :param name:
        :param email:
        """

        self.name = name
        self.email = email
        Contact.all_contacts.append(self)

    # repr, dwa obiekty
    def __repr__(self) -> str:  # __str__ tez bedzie nadpisany
        return f"{self.name} {self.email}"


class Suplier(Contact):
    """
    Klasa dziedziczy po klasie Contact
    """

    def order(self, order):
        print(f"{order} zamówiono od {self.name}")


c1 = Contact("Radek", "radek@wp.pl")
c2 = Contact("Tomek", "tomek@wp.pl")
c3 = Contact("Anna", "anna@wp.pl")

print(c1.all_contacts)
# [Radek radek@wp.pl, Tomek tomek@wp.pl, Anna anna@wp.pl]

print(Contact.all_contacts)
# [Radek radek@wp.pl, Tomek tomek@wp.pl, Anna anna@wp.pl]

print(c1)  # Radek radek@wp.pl
print(c1.x)
print(c2.x)
print(Contact.x)
# Test
# Test
# Test

c2.x = "TEST2"
print(c1.x)
print(c2.x)
print(Contact.x)
# Test
# TEST2
# Test

c2.z = "Radek"
print(c2.z)  # Radek

sup1 = Suplier("Kasia", "kasia@wp.pl")
print(sup1)  # Kasia kasia@wp.pl
print(sup1.all_contacts)
# [Radek radek@wp.pl, Tomek tomek@wp.pl,
# Anna anna@wp.pl, Kasia kasia@wp.pl]

sup1.order("kawa")
# kawa zamówiono od Kasia

print(Contact.all_contacts.search("Radek"))
# [Radek radek@wp.pl]

contact_list = ContactList()
print(contact_list)  # []
contact_list.append("Radek")
print(contact_list)  # ['Radek']

osoba = Contact.all_contacts.search("Radek")
for i in osoba:
    print(i)
    print(i.name)
    print(i.email)


# Radek radek@wp.pl
# Radek
# radek@wp.pl

# zrobic klase Friend dzidziczącą po suplier
# nr telefonu

class Friend(Suplier):
    """
    Klasa dziedziczy po klasie Suplier
    """

    def __init__(self, name, email, phone="000000000"):
        super().__init__(name, email)  # super() - klasa nadrzędna
        self.phone = phone

    def __repr__(self) -> str:  # __str__ tez bedzie nadpisany
        return f"{self.name} {self.email} +48{self.phone}"


f1 = Friend("Marek", 'mark@gov.pl')
f2 = Friend("Kamil", 'kamil@gov.pl', "500600700")

print(f1, f2)  # Marek mark@gov.pl +48000000000 Kamil kamil@gov.pl +48500600700

print(Contact.all_contacts)
# [Radek radek@wp.pl, Tomek tomek@wp.pl, Anna anna@wp.pl, Kasia kasia@wp.pl,
# Marek mark@gov.pl +48000000000, Kamil kamil@gov.pl +48500600700]

from pprint import pprint

pprint(Contact.all_contacts)
# Tomek tomek@wp.pl,
#  Anna anna@wp.pl,
#  Kasia kasia@wp.pl,
#  Marek mark@gov.pl +48000000000,
#  Kamil kamil@gov.pl +48500600700]

# kolejnośc rozwiazywania nazw
print(Friend.__mro__)
# (<class '__main__.Friend'>, <class '__main__.Suplier'>, <class '__main__.Contact'>,
# <class 'object'>)
