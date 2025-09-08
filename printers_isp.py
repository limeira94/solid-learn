from abd import ABC, abstractmethod

"""
This implementation violates the ISP because it forces OldPrinter to expose
an interface that the class doesn't implement or need. To fix this issue,
you should separate the interfaces into smaller and more specific classes.
Then you can create concrete classes by inheriting from multiple interface 
classes as needed.
"""
class Printer(ABC):
    @abstractmethod
    def print(self, document):
        pass
    
    @abstractmethod
    def fax(self, document):
        pass
    
    @abstractmethod
    def scan(self, document):
        pass
    

class OldPrinter(Printer):
    def print(self, document):
        print(f"Printing {document} in black and white...")
    
    def fax(self, document):
        raise NotImplementedError("Fax not supported.")
    
    def scan(self, document):
        raise NotImplementedError("Scan not supported.")
    

class ModernPrinter(Printer):
    def print(self, document):
        print(f"Printing {document} in color...")
    
    def fax(self, document):
        print(f"Faxing {document}...")
    
    def scan(self, document):
        print(f"Scanning {document}...")
        
"""
Now Printer, Fax, and Scanner are base classes that provide specific interfaces
with a single responsibility each. To create OldPrinter, you only inherit the Printer
interface. This way, the class won't have unused methods. To create the ModernPrinter
class, you need to inherit from all the interfaces. In short, you've
segregated the Printer interface.
"""
class Printer(ABC):
    @abstractmethod
    def print(self, document):
        pass

class Fax(ABC):
    @abstractmethod
    def fax(self, document):
        pass

class Scanner(ABC):
    @abstractmethod
    def scan(self, document):
        pass


class OldPrinter(Printer):
    def print(self, document):
        print(f"Printing {document} in black and white...")


class ModernPrinter(Printer, Fax, Scanner):
    def print(self, document):
        print(f"Printing {document} in color...")
    
    def fax(self, document):
        print(f"Faxing {document}...")
    
    def scan(self, document):
        print(f"Scanning {document}...")
