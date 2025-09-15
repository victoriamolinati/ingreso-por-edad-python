 # Paso 1: Solicitar al usuario que ingrese la edad de cliente

edad = int(input("Por favor, ingresa tu edad: "))

 #Paso 2: Verificar si la edad ingresada, cumple con el requisito para ingresar a la discoteca
#TERNARIO
permitido = True if edad >= 18 else False

#if edad >= 18:
#    permitido = True
#else:
#    permitido = False

 #Paso 3: Mostrar al usuario si su cliente puede o no ingresar a la discoteca

if permitido:
    print("Puedes ingresar a la discoteca")
else:
    print("Lo sentimos mucho, no se puede ingresar a la discoteca siendo menor de edad")
