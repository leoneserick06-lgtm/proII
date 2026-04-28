# funciones: capitalize(), count(), find()

texto = "me gusta programar en python"

# 1. capitalize() 
print(texto.capitalize())

# 2. count()
print(f"La palabra 'python' aparece {texto.count('python')} veces")

# 3. find()
posicion = texto.find("programar")
print(f"La palabra 'programar' esta en la posicion {posicion}")
