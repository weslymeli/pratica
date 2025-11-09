import random
option=["Piedra","Papel","Tijera"]
i="" 
p=1               
puntosu=0
puntosc=0
print("bienvedido al juego, disfruta")
print("cada q ganes sumaras 2 puntos, pero si pierdes o empatas no sumas puntos")
while i!="no":
    usuario=input(f"turno {p}.Elige piedra, papel o tijera: ").title()   
    computadora=random.choice(option)
    print(f"La computadora eligió: {computadora}")

    if usuario==computadora:
      print(f"Empataron") 
      puntosu+=0
      puntosc+=0
      print(f"por empate no suma puntos")
    elif (usuario=="Piedra" and computadora=="Tijera"):
      print(f"has ganado")
      puntosu+=2
      puntosc+=0
      print(f"has sumado 2 puntos tu putaje ahora es de: {puntosu}")
    elif (usuario=="Papel" and computadora=="Piedra"):
      print(f"has ganado")
      puntosu+=2
      puntosc+=0
      print(f"has sumado 2 puntos tu putaje ahora es de: {puntosu}")
    elif (usuario=="Tijera" and computadora=="Papel"):
      print(f"has ganado")
      puntosu+=2
      puntosc+=0
      print(f"has sumado 2 puntos tu putaje ahora es de: {puntosu}")
    else:
      print(f"has perdido")
      puntosc+=2
      puntosu+=0
      print(f"La computadora ha sumado 2 puntos su putaje ahora es de: {puntosc}")
    i=input("quieres seguir jugando? (si/no)")
    p+=1
print(f"Tu puntuacion final es de: {puntosu}")
print(f"El puntaje final de la computadora es de: {puntosc}")
if puntosu > puntosc:
    print("Has ganado el juego")
elif puntosu < puntosc:
    print("La computadora ha ganado el juego")
else:
    print("empataron los dos")   
