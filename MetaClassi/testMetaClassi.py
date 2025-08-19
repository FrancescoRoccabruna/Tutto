class MetaTest(type):
    def __new__(mcs, name, bases, namespace):
        if 'save' not in namespace:
            raise TypeError(f"La classe {name} deve avere un metodo save()")
        return super().__new__(mcs, name, bases, namespace)
    

class ClassTest(metaclass=MetaTest):
    def save():
        pass