print("hola mundo desde python")
#variables numericas
edad=25 #Entera
altura=1.23 #flotante
bandera= True #booleano
nombre ="wilfredo" #string
print("\nprint tradicional")
print("_______________________________________")
print("mi nombre es:", nombre)
print("mi edad es:", edad)
print("mi altura es:", altura)
print("estoy vivo:", bandera)

#entrada de datos
print("\nEntrada de datos")
print("_______________________________________")
nombre=input("Ingresa tu nombre: ")
edad=int(input("Ingresa tu edad: "))
altura=float(input("Ingrese tu altura: "))
bandera=input("Estas vivo? (True/False): ")
#segunda forma de imprimir
print("\nprint moderno")
print("_______________________________________")
print(f"mi nombre es:{nombre}")
print(f"mi edad es:{edad}")
print(f"mi nombre es:{altura}")
print(f"Estoy vivo:{bandera}")