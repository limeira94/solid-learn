from pathlib import Path
from zipfile import ZipFile

"""
This class violates the SRP because it has two reasons for changing its
internal implementation. To fix this issue and make your design more
robust, you can split the class into two smaller, more focused classes,
each with its own specific responsibility.
"""
class FileManager:
    def __init__(self, filename):
        self.path = Path(filename)
    
    def read(self, encoding='utf-8'):
        return self.path.read_text(encoding)
    
    def write(self, data, encoding='utf-8'):
        self.path.write_text(data, encoding)
        
    def compress(self):
        with ZipFile(self.path.with_suffix('.zip'), mode="w") as archive:
            archive.write(self.path)
    
    def decompress(self):
        with ZipFile(self.path.with_suffix('.zip'), mode="r") as archive:
            archive.extractall()


"""
Now you have two smaller classes, each having only a single responsibility.
These two classes are smaller, so they're more manageable.
They're also easier to reason about, test, and debug.
"""
class FileManager:
    def __init__(self, filename):
        self.path = Path(filename)
    
    def read(self, encoding='utf-8'):
        return self.path.read_text(encoding)
    
    def write(self, data, encoding='utf-8'):
        self.path.write_text(data, encoding)
    
class ZipFileManager:
    def __init__(self, filename):
        self.path = Path(filename)
        
    def compress(self):
        with ZipFile(self.path.with_suffix('.zip'), mode="w") as archive:
            archive.write(self.path)
    
    def decompress(self):
        with ZipFile(self.path.with_suffix('.zip'), mode="r") as archive:
            archive.extractall()