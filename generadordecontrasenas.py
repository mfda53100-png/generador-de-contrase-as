import random
caracteres="+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
barbie=input("Ingrese la longitud de la contraseña que desea generar: ")
contrasena=""

for i in range(int(barbie)):
    contrasena=contrasena+random.choice(caracteres)
print("su contrasena generada es: ",contrasena)