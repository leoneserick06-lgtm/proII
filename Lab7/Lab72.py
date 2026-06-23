N = int(input("Ingrese un numero par para el orden de la matriz identidad: "))

if N % 2 != 0:
    print("Error: El numero debe ser par")
else:
    print(f"\nMatriz identidad de orden {N}:\n")
    for i in range(N):
        for j in range(N):
            if i == j:
                print("1", end=" ")
            else:
                print("0", end=" ")
        print()  