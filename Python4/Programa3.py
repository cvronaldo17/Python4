#Programa3
#CristianRonaldoVillalvazoGonzalez
respuesta="x"
tot=0
divi=0
while (respuesta !="N") or (respuesta !="n"):
    cal=int(input("Ingresa una calificacion"))
    divi=divi+1
    tot=tot+cal
    respuesta=input("¿Deseas continuar? [S][N]")
    if (respuesta == "N") or (respuesta == "n"):
        break
prom=tot/divi
print("El promedio de las calificaciones es: ",prom)
print("FIN DEL PROGRAMA")


