#programa de provincias y comarcas 

#provincias de Panama 
provincias = ["Bocas del Toro", "Cocle", "Colon", "Chiriqui", "Darien", "Herrera", "Los Santos", "Panama", "Veraguas", "Panama Oeste"]

#Comarcas de Panama 
comarcas = ["Guna Yala", "Embera-Wounaan", "Ngabe-Bugle", "Naso Tjer Di", "Madugandi", "Wargandi"]

# Las conviertos a tuplas para que no se puedan modificar 
provincias_fijas = tuple(provincias)
comarcas_fijas = tuple(comarcas)

print("=== PROVINCIAS DE PANAMA (orden fijo) ===")
contador = 1
for provincias in provincias_fijas: 
    print(contador, ". ", provincias)
    contador = contador + 1

print("\n=== COMARCAS DE PANAMA (orden fijo) ===")
for i in range(len(comarcas_fijas)):
    print(i + 1, ". ", comarcas_fijas[i])

print("\n--- INTENTANDO MODIFICAR ---")

try:
    provincias_fijas[0] = "Provincia Nueva"
    print("Si se pudo cambiar")
except: 
    print("ERROR: no se puede cambiar la provincia porque es tupla")

try:
    comarcas_fijas.append("Comarca Nueva")
    print("Si se pudo agregar")
except: 
    print("ERROR: No se puede agregar comarca porque es tupla")

print("\nCONCLUSION: No se puede modificar el orden de provincias y comarcas")
            
          





