class Car:
    """
    Klasa opsująca samochód
    """

    def __init__(self, model):
        self.__model = model

    @property
    def model(self):
        """
        getter - odczyt pola
        :return:
        """
        return self.__model


car = Car("Mercedes")  # Mercedes

print(car.model)  # Mercedes
