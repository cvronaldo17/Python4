#Programa2
#CristianRonaldoVillalvazoGonzalez
respuesta="x"
while (respuesta !="N") or (respuesta !="n"):
    cuidad=input("Ingresa una ciudad")
    respuesta=input("¿Deseas continuar? [S][N]")
    if (respuesta == "N") or (respuesta == "n"):
        break
print("FIN DEL PROGRAMA")