
class Printer:

    def __init__(self, capacity, color, printer_type):
        self.capacity = capacity
        self.color = color
        self.printer_type = printer_type

    def display(self):
        print("Print Capacity:", self.capacity)
        print("Color:", self.color)
        print("Printer Type:", self.printer_type)


printer1 = Printer(20, "Color", "Inkjet")
printer2 = Printer(30, "Monochrome", "Laser")
printer3 = Printer(15, "Color", "Deskjet")

print("Printer 1:")
printer1.display()
print("Object ID:", id(printer1))

print("\nPrinter 2:")
printer2.display()
print("Object ID:", id(printer2))

print("\nPrinter 3:")
printer3.display()
print("Object ID:", id(printer3))
