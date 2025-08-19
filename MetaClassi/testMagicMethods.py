class Singleton:
    _oggetto = None

    def __new__(cls):
        if cls._oggetto is None:
            cls._oggetto = super().__new__(cls)
        return cls._oggetto


test = Singleton()

test2 = Singleton()

print(test is test2)
