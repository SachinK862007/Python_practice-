class Complex:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    def display(self):
        print(f"{self.real} + {self.imag}i")

def add_complex(c1, c2):
    real_part = c1.real + c2.real
    imag_part = c1.imag + c2.imag
    return Complex(real_part, imag_part)

# Main Program
r1 = float(input("Enter real part of first complex number: "))
i1 = float(input("Enter imaginary part of first complex number: "))

r2 = float(input("Enter real part of second complex number: "))
i2 = float(input("Enter imaginary part of second complex number: "))

c1 = Complex(r1, i1)
c2 = Complex(r2, i2)

result = add_complex(c1, c2)

print("First Complex Number:")
c1.display()

print("Second Complex Number:")
c2.display()

print("Sum of Complex Numbers:")
result.display()
