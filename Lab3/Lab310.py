# funciones: isdigit(), isalpha(), isspace()

# pruebas con diferentes tipos de texto
valor1 = "12345"
valor2 = "Python"
valor3 = "   "
valor4 = "Hola Mundo123"

# 1. isdigit() - ¿son solo digitos?
print(f"'{valor1}' son solo digitos? {valor1.isdigit()}") # true

print(f"'{valor2}' son solo digitos? {valor2.isdigit()}") # false 

# 2. isalpha() - ¿son solo letras?
print(f"'{valor2}' son solo letras? {valor2.isalpha()}") # true

print(f"{valor4}' son solo letras? {valor4.isalpha()}") # false

# 3. isspace() - ¿son solo espacios?
print(f"'{valor3}' son solo espacios? {valor3.isspace()}") # true

