print("hola mundo desde python")

#VARIBALES NUMÉRICAS
edad = 25  # VARIABLE DE TIPO ENTERO

altura = 1.775 #VARIBALE DE TIPO FLOTANTE

bandera = True #VARIABLE BOOLEANO

nombre = "Bruno Dias" #VARIBALE STRING

#PRIMERA FORMA DE IMPRIMIR VARIABLES
print("Print tradicional")
print("-------------------------------------")
print("Mi nombre es:", nombre)
print("Mi edad es:", edad)
print("Mi altura es:", altura)
print("Estoy vivo:", bandera)

#SEGUNDA FORMA DE IMPRIMIR VARIABLES
print("\nPrint moderno")
print("------------------------------------")
print(f"Mi nombre es: {nombre}")
print(f"Mi edad es: {edad}")
print(f"Mi altura es: {altura}")
print(f"Estoy vivo: {bandera}")

#ENTRADA DE DATOS
print("\nEntrada de datos")
print("-------------------------------------")
nombre = input("Ingresa tu nombre: ")
edad = int(input("Ingresa tu edad: "))
altura = float(input("Ingresa tu altura: "))
bandera = input("Estas vivo? (True/False): ")

print("\nPrint moderno")
print("------------------------------------")
print(f"Mi nombre es: {nombre}")
print(f"Mi edad es: {edad}")
print(f"Mi altura es: {altura}")
print(f"Estoy vivo: {bandera}")