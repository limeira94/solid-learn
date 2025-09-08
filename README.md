# SOLID

## Object-Oriented Design in Python: The SOLID Principles


### Single Responsibility Principle (SRP)
The single-responsability principle (SRP) comes from Robert C. Martin (Uncle Bob).

A class should have only one principle states that

This means that a class should have only one responsibility, as expressed through its methods. If a class takes care of more than one task, then you should separate those tasks into separate classes.

Responsibility isn't directly tied to the number of methods but to the core task that your class is responsible for, depending on your idea of what the class represents in your code. 


### Open-Closed Principle (OCP)
The open-closed principle (OCP) for object-oriented design was originally introduced by Bertrand Meyer in 1988.

Software entities (classes, modules, functions, etc.) should be open for extension, but closed for modification.


### Liskov Substitution Principle (LSP)
The Liskov substitution principle (LSP) was introduced by Barbara Liskov in 1987.

Subtypes must be substitutable for their base types

In practice, this principle is about making your subclasses behave like their base
classes, without breaking anyone's expectations when they call the same methods.

### Interface Segregation Principle (ISP) 
The interface segregation principle (ISP) comes from the same mind as the single-responsibility principle, Robert C. Martin (Uncle Bob).

Clients should not be forced to depend upon methods that they do not use.
Interfaces belong to clients, not to hierarchies.

In this case, clients are classes and subclasses, and interfaces consist of methods and attributes. In other words, if a class doesn't use particular methods or attributes, then those methods and attributes should be segregated into more specific classes.

### Dependency Inversion Principle (DIP)
The dependency inversion principle (DIP) is the last principle in the SOLID set.

Abstractions should not depend upon details. Details should depend upon abstractions.
