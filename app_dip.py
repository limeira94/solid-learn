
"""
In this example, the FrontEnd class depends ont he BackEnd class and its concrete
implementation. You can say that both classes are tightly coupled. This coupling can
lead to scalability issues. For example, say that your app is growing fast, and you
want the app to be able to read data from a REST API. How would you do that?
You may think of adding a new method to BackEnd to retrieve the data form the REST
API. However, that will also require you to modify the FrontEnd, which should be closed
to modification, according to the open-closed principle (OCP).
"""
class FrontEnd:
    def __init__(self, back_end):
        self.back_end = back_end
        
    def display_data(self):
        data = self.back_end.get_data_from_database()
        print(f"Displaying data: {data}")

class BackEnd:
    def get_data_from_database(self):
        return "Data from database"
    
"""
To fix the issue, you can apply the dependency inversion principle and make your
classes depend on abstractions rather than on concrete implementations like BackEnd.
In this specific example, you can introduce a DataSource class that provides
the interface to use in your concrete classes.
"""
from abc import ABC, abstractmethod

class FrontEnd:
    def __init__(self, data_source):
        self.data_source = data_source
    
    def display_data(self):
        data = self.data_source.get_data()
        print(f"Displaying data: {data}")


class DataSource(ABC):
    @abstractmethod
    def get_data(self):
        pass
    
class Database(DataSource):
    def get_data(self):
        return "Data from database"
    
class API(DataSource):
    def get_data(self):
        return "Data from REST API"