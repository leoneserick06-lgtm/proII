import string

def limpiar_texto(texto):
    """Limpia signos de puntuación y convierte a minúsculas"""
    texto_limpio = texto.lower()
    for signo in string.punctuation:
        texto_limpio = texto_limpio.replace(signo, "")
    return texto_limpio

def contar_palabras_unicas(texto):
    """Devuelve la cantidad de palabras diferentes"""
    texto_limpio = limpiar_texto(texto)
    palabras = texto_limpio.split()
    palabras_unicas = set(palabras)
    return len(palabras_unicas)

def palabra_mas_larga(texto):
    """Encuentra y retorna la palabra con mayor longitud"""
    texto_limpio = limpiar_texto(texto)
    palabras = texto_limpio.split()
    if not palabras:
        return ""
    palabra_larga = max(palabras, key=len)
    return palabra_larga

def frecuencia_caracteres(texto):
    """Cuenta cuántas veces aparece cada letra y muestra porcentaje"""
    texto_limpio = limpiar_texto(texto)
    # Elimina los espacios 
    texto_sin_espacios = texto_limpio.replace(" ", "")
    
    if len(texto_sin_espacios) == 0:
        print("No hay caracteres para analizar")
        return
    
    frecuencia = {}
    for letra in texto_sin_espacios:
        if letra.isalpha():
            frecuencia[letra] = frecuencia.get(letra, 0) + 1
    
    total = len(texto_sin_espacios)
    print("\n--- FRECUENCIA DE CARACTERES ---")
    for letra in sorted(frecuencia.keys()):
        porcentaje = (frecuencia[letra] / total) * 100
        print(f"'{letra}': {frecuencia[letra]} veces ({porcentaje:.1f}%)")

print("=== ANALIZADOR DE TEXTO ===\n")
texto_usuario = input("Ingrese un texto largo: ")

print("\n--- RESULTADOS ---")
print(f"Cantidad de palabras diferentes: {contar_palabras_unicas(texto_usuario)}")
print(f"Palabra mas larga: '{palabra_mas_larga(texto_usuario)}'")
frecuencia_caracteres(texto_usuario)


