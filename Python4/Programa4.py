#Programa4
#CristianRonaldoVillalvazoGonzalez
respuesta="x","X"
while (respuesta !="N") or (respuesta !="n"):
    num=int(input("Ingresa un numero: "))
    doble=num*2
    print("El doble es", doble)
    respuesta=input("¿Deseas continuar? [S][N]")
    if (respuesta == "N") or (respuesta == "n"):
        break
print("FIN DEL PROGRAMA")