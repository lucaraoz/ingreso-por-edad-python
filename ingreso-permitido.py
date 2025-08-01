#Paso1. Solicitar al usuario que ingrese la edad de su cliente.
edad = int(input("Por favor, ingresá la edad de la persona que quiere ingresar a tu local: "))

#Paso2. Verificar si la edad ingresada cumple con el requisito para entrar al local.
permitido = True if edad >= 18 else False  #Ternario, ahorras lineas de código

#Paso3. Mostrar al usuario si su cliente puede o no entrar al local.
if permitido:
   print("La persona puede entrar.")
else:
   print("La persona no puede entrar, ES MENOOOOOR!")