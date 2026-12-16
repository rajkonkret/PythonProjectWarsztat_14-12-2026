class Contact:
    """
    Klasa Contact
    """
    all_contacts = []  # lista wspólna dla wszystkich obiektów klasy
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
