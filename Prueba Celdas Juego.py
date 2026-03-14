
import numpy as np
import pygame,sys
from pygame.locals import *
									#|
									#|
									#|									--- (1) ---
									#| Esto es un caos, nose si podré narrarlo, pero la cosa es, una pantalla con celdas 
									#| (para entender como es la pantalla ver el video de youtube del canal "dot cvs" link: https://www.youtube.com/watch?v=qPtKv9fSHZY&t=402s
									#|que llenaremos y se llenan no solo con 1 o 0, sino con mas "triggers" posibles, usando asi 
									#| el 1 para dibujar al personaje y el 2 para los "bloques" o construcciones caminables.
									#|
									#|
									#|
									#|									--- (2) ---
									#| 
									#| luego hay 4 variables que definen, como se mostrará al personaje, y en donde.: los "Movimientos"
									#| Estas son Quieto(), MovRight(), MovLeft(), MovTop(), las que dibujan al personaje y trasladan
									#| su posicion en 3 unidad (de a 1 paso por ciclo "ck") a su vez fijandose si pueden moverse 
									#| o si pasaran a llamar a Quieto(), siendo esta la forma que tiene el personaje al estar quieto.
									#|
									#| Los Movimientos tienen etapas, derecha e izquierda solo 3, Arriba 10, quieto 1. 
									#| Esto se define al momento de presionar el boton, donde el contador "ck" crece hasta
									#| cierto valor .
									#| En estas etapas se dibuja el "movimiento" y se avanza el contador de etapa "ck".
									#|
									#|
									#|
									#|									--- (3) ---
									#|
#while True:
#	h=h+1							#|
#	Estado=np.zeros((NCellx, NCelly))
#	screen.fill(colorFondo)			#| Aca al principio del while Borra todas las celdas (estado =0 para todas con un operador de la 
									#| librería: "numpy") y lleno la pantalla de negro incluso antes de dibujar el mapa.
									#|		
	#Dibuje unos bloques			#| (Como la pantalla se borra a cada vuelta, para mantener los bloques ahí debemos dibujarlos
									#| en cada vuelta, poreso guardamos sus posiciones en un par de listas X0[] e Y0[], de las cuales
									#| metemos y sacamos elementos, siempre de forma pareja, y su cantidad total la expresamos como 
									#| "BLOQUES")
#	for l in range(0,BLOQUES):		#| Aca es cuando en un "for" le damos en cada vuelta el valor de "bloque" cada celda indicada  
#		Estado[X0[l],Y0[l]]=2		#| por los pares (X0, Y0)
									#|
									#|
									#|
									#| Luego en el While se verifica como estan esos "ck", y si los encuentra mayores que 0 cumple sus 
									#| funciones de graficar y mover. Permite que si está saltando y a la vez se quiere mover a la
									#| derecha o izquierda, grafica el salto y sigue moviendo explicitando el movimiento en "x".
									#|
									#|
									#|
									#|
									#|
									#|
									#|									--- (4) ---
									#|
									#| Ya en esta altura suceden algunos sucesos basicos como dibujar los cuadrados de la pantalla 
									#| (para esto denuevo ver video citado en (1)) y volver los contadores "ck" a sus valores maximos 
									#| cuando llegan a 0 (para que el dibujado sea ciclico mientras dejas presionado el boton).
									#| 
									#| Luego empieza la programacion de los eventos, los botones que apretamos.
									#| Esta parte 
									#| 
									#|
									#|

def data():
	print("hello world")

#  -   - -----------------------------------------------(1) explica desde aca

ancho=1000
alto=500

Vuelta0=True

pygame.init
ventana=pygame.display.set_caption("Rejilla Juego de la Vida")
screen= pygame.display.set_mode((ancho, alto))

colorFondo = (25, 25, 25)

screen.fill(colorFondo)

NCellx, NCelly = 100, 50

dimCx= ancho/NCellx
dimCy= alto/NCelly

Ancho=int(ancho/dimCx)
Alto=int(alto/dimCx)

ParedDer=Ancho-2
ParedIzq=0
MAX_BLOQU=600
Estado = np.zeros((NCellx, NCelly))

ck1=0
ck2=0
ck3=0
Timerfin=True
HoldmovRight=False
HoldmovLeft=False
HoldmovTop=False

SALTO=10

BloqRight=False
BloqLeft=False

BLOQUES = 11	#valor inicial igualal tamaño de los array X0 e Y0---
#																	|																			
X0=[65, 65, 66, 66, 67, 67, 68, 68, 69, 69, 70, 70]	# (ESTOS)  <-----
Y0=[49, 48, 49, 48, 49, 48, 49, 48, 49, 48, 49, 48] # 

posicion=[50, 49]

GORDO0=3
GORDO=GORDO0

disparo=False
CuerMando=0
aRMA=1
CreaProyec=0
VProyec=[0]
X0Proyec=[0]
Y0Proyec=[0]
Velproyectil=10
UltMov=0

altopj=7

RadioExpBala=3

DispRealiz=0
BloquesDest=0


#  -   - -----------------------------------------------(1)  Hasta aca.



def CREABLOQUES(XInput, YInput, GORDOInput, BLOQUES2):
	for i in range(GORDOInput):
		for l in range(GORDOInput):
			try:
				if i==1:
					if l==1:
						if Estado[int(XInput/dimCx),int(YInput/dimCy)]==2:
							pass
						else:
							X0.append(int(XInput/dimCx))
							Y0.append(int(YInput/dimCy))
							BLOQUES2=BLOQUES2+1

				if Estado[int(XInput/dimCx+i),int(YInput/dimCy)+l]==2:
					pass
				else:
					X0.append(int(XInput/dimCx)+i)
					Y0.append(int(YInput/dimCy)+l)
					BLOQUES2=BLOQUES2+1

				if Estado[int(XInput/dimCx+i),int(YInput/dimCy)-l]==2:
					pass
				else:
					X0.append(int(XInput/dimCx)+i)
					Y0.append(int(YInput/dimCy)-l)
					BLOQUES2=BLOQUES2+1

				if Estado[int(XInput/dimCx-i),int(YInput/dimCy)+l]==2:
					pass
				else:
					X0.append(int(XInput/dimCx)-i)
					Y0.append(int(YInput/dimCy)+l)
					BLOQUES2=BLOQUES2+1

				if Estado[int(XInput/dimCx-i),int(YInput/dimCy)-l]==2:
					pass
				else:
					X0.append(int(XInput/dimCx)-i)
					Y0.append(int(YInput/dimCy)-l)
					BLOQUES2=BLOQUES2+1

			except IndexError:
				print("EXCEPT ERROR", i, l)



	return BLOQUES2






def DESTBLOQUE(XInput,YInput,GORDOInput, BLOQUES2, pixel):

	if pixel==0:
#EN ESTE CASO XINPUT E YINPUT YA SON POSICIONES EN LA REJILLA Y NO PIXELES.
		XInputX=XInput
		YInputY=YInput
		NewBLOQUES2=BLOQUES2
		pass
	else:	
		XInputX=int(XInput/dimCx)
		YInputY=int(YInput/dimCy)

		NewBLOQUES2=BLOQUES2
	for i in range(0,len(X0)):
		for l in range(0,GORDOInput):
			for h in range(0,GORDOInput):
				try:
					print("DESTBLOQUE",i,l,h,XInput, XInputX)
					if X0[i]==XInputX+l:
						if Y0[i]==YInputY+h:
							X0.pop(i)
							Y0.pop(i)
							NewBLOQUES2=NewBLOQUES2-1

					elif X0[i]==XInputX+l:
						if Y0[i]==YInputY-h:
							X0.pop(i)
							Y0.pop(i)
							NewBLOQUES2=NewBLOQUES2-1

					elif X0[i]==XInputX-l:
						if Y0[i]==YInputY+h:
							X0.pop(i)
							Y0.pop(i)
							NewBLOQUES2=NewBLOQUES2-1

					elif X0[i]==XInputX-l:
						if Y0[i]==YInputY-h:
							X0.pop(i)
							Y0.pop(i)
							NewBLOQUES2=NewBLOQUES2-1
				except IndexError:
					print("INDEX ERROR", i)
					pass


	BLOQUES2=NewBLOQUES2
	return BLOQUES2




def DisparoDer():

	print(CreaProyec)
	print("DISP DER Por ahora nada en concreto")
	print(UltMov)
	
def DisparoIzq():

	print(CreaProyec)
	print(UltMov)
	
	print("DISP IZQ Por ahora nada en concreto")


#  -   - -----------------------------------------------(2) explica desde aca

def Quieto():

	Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-7]=1
	Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-7]=1
	Estado[posicion[CuerMando], posicion[CuerMando+1]-7]=1
	Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-6]=1
	Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-6]=1
	Estado[posicion[CuerMando], posicion[CuerMando+1]-6]=1
	Estado[posicion[CuerMando], posicion[CuerMando+1]-5]=1
	Estado[posicion[CuerMando], posicion[CuerMando+1]-4]=1
	Estado[posicion[CuerMando], posicion[CuerMando+1]-3]=1
	Estado[posicion[CuerMando], posicion[CuerMando+1]-2]=1
	Estado[posicion[CuerMando], posicion[CuerMando+1]-1]=1
	Estado[posicion[CuerMando], posicion[CuerMando+1]]=1


def MovRight():
	if ck1==3:
		try:
			if Estado[posicion[CuerMando],posicion[CuerMando+1]+1]==0:
				posicion[CuerMando+1]=posicion[CuerMando+1]+1
			else:
				pass
		except IndexError:
			pass
		if posicion[CuerMando]+2>Ancho-2:
			Quieto()
		else:
			posicion[CuerMando]=posicion[CuerMando]+1
			Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-7]=1
			Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-7]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-7]=1
			Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-6]=1
			Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-6]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-6]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-5]=1
			Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-4]=1
			Estado[posicion[CuerMando]-2, posicion[CuerMando+1]-4]=1
			Estado[posicion[CuerMando]-2, posicion[CuerMando+1]-3]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-4]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-3]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-2]=1
			Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-2]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-1]=1
			Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-1]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]]=1
	if ck1==2:
		try:
			if Estado[posicion[CuerMando],posicion[CuerMando+1]+1]==0:
				posicion[CuerMando+1]=posicion[CuerMando+1]+1
			else:
				pass
		except IndexError:
			pass

		if posicion[CuerMando]+2>Ancho-2:
			Quieto()
		else:
			posicion[CuerMando]=posicion[CuerMando]+1
			Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-7]=1
			Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-7]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-7]=1
			Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-6]=1
			Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-6]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-6]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-5]=1
			Estado[posicion[CuerMando]+2, posicion[CuerMando+1]-4]=1
			Estado[posicion[CuerMando]+2, posicion[CuerMando+1]-3]=1
			Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-3]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-4]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-3]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-2]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-1]=1
			Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-1]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]]=1
	if ck1==1:
		try:
			if Estado[posicion[CuerMando],posicion[CuerMando+1]+1]==0:
				posicion[CuerMando+1]=posicion[CuerMando+1]+1
			else:
				pass
		except IndexError:
			pass
		if posicion[CuerMando]+2>Ancho-2:
			Quieto()
		else:

			posicion[CuerMando]=posicion[CuerMando]+1
			Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-7]=1
			Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-7]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-7]=1
			Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-6]=1
			Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-6]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-6]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-5]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-4]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-3]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-2]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-1]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]]=1


def MovLeft():	
	if ck2==3:
		try:
			if Estado[posicion[CuerMando],posicion[CuerMando+1]+1]==0:
				posicion[CuerMando+1]=posicion[CuerMando+1]+1
				
		except IndexError:
			pass
		if posicion[CuerMando]-2<0:
			Quieto()
		else:

			posicion[CuerMando]=posicion[CuerMando]-1
			Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-7]=1
			Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-7]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-7]=1
			Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-6]=1
			Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-6]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-6]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-5]=1
			Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-4]=1
			Estado[posicion[CuerMando]+2, posicion[CuerMando+1]-4]=1
			Estado[posicion[CuerMando]+2, posicion[CuerMando+1]-3]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-4]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-3]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-2]=1
			Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-2]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-1]=1
			Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-1]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]]=1
	if ck2==2:
		try:
			if Estado[posicion[CuerMando],posicion[CuerMando+1]+1]==0:
				posicion[CuerMando+1]=posicion[CuerMando+1]+1
			else:
				pass
		except IndexError:
			pass
		if posicion[CuerMando]-2<0:
			Quieto()
		else:

			posicion[CuerMando]=posicion[CuerMando]-1
			Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-7]=1
			Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-7]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-7]=1
			Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-6]=1
			Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-6]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-6]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-5]=1
			Estado[posicion[CuerMando]-2, posicion[CuerMando+1]-4]=1
			Estado[posicion[CuerMando]-2, posicion[CuerMando+1]-3]=1
			Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-3]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-4]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-3]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-2]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-1]=1
			Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-1]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]]=1
	if ck2==1:
		try:
			if Estado[posicion[CuerMando],posicion[CuerMando+1]+1]==0:
				posicion[CuerMando+1]=posicion[CuerMando+1]+1
			else:
				pass
		except IndexError:
			pass
		if posicion[CuerMando]-2<0:
			Quieto()
		else:

			posicion[CuerMando]=posicion[CuerMando]-1
			Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-7]=1
			Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-7]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-7]=1
			Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-6]=1
			Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-6]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-6]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-5]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-4]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-3]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-2]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]-1]=1
			Estado[posicion[CuerMando], posicion[CuerMando+1]]=1


def MovUp():	
	if ck3>0:
		if SALTO/2<ck3<SALTO+1:
			if Estado[posicion[CuerMando],posicion[CuerMando+1]-1]==0:
				posicion[CuerMando+1]=posicion[CuerMando+1]-1
			else:
				pass
		elif 0<ck3<(SALTO/2)+1:
			try:
				if Estado[posicion[CuerMando],posicion[CuerMando+1]+1]==0:
					posicion[CuerMando+1]=posicion[CuerMando+1]+1
			except IndexError:
				posicion[CuerMando+1]=49
		Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-7]=1
		Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-7]=1
		Estado[posicion[CuerMando], posicion[CuerMando+1]-7]=1
		Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-6]=1
		Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-6]=1
		Estado[posicion[CuerMando], posicion[CuerMando+1]-6]=1
		Estado[posicion[CuerMando], posicion[CuerMando+1]-5]=1
		Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-4]=1
		Estado[posicion[CuerMando]+2, posicion[CuerMando+1]-4]=1
		Estado[posicion[CuerMando]+2, posicion[CuerMando+1]-3]=1
		Estado[posicion[CuerMando]-2, posicion[CuerMando+1]-4]=1
		Estado[posicion[CuerMando]-2, posicion[CuerMando+1]-3]=1
		Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-3]=1
		Estado[posicion[CuerMando], posicion[CuerMando+1]-4]=1
		Estado[posicion[CuerMando], posicion[CuerMando+1]-3]=1
		Estado[posicion[CuerMando]+1, posicion[CuerMando+1]-3]=1
		Estado[posicion[CuerMando]+2, posicion[CuerMando+1]-3]=1
		Estado[posicion[CuerMando]+2, posicion[CuerMando+1]-2]=1
		Estado[posicion[CuerMando], posicion[CuerMando+1]-2]=1
		Estado[posicion[CuerMando], posicion[CuerMando+1]-1]=1
		Estado[posicion[CuerMando]-1, posicion[CuerMando+1]-1]=1
		Estado[posicion[CuerMando], posicion[CuerMando+1]]=1


#  -   - -----------------------------------------------(2) explica hasta aca.  - Ver arriba

pygame.init()
LabelSys1=pygame.font.SysFont("Calibri", 20)
fnt=20

#  -   - -----------------------------------------------(3) explica desde aca.  - Ver arriba
h=0

#empieza el juego.
while True:
	h=h+1											# h= variable "tiempo"
	Estado=np.zeros((NCellx, NCelly))				#limpia el estado de las celdas
	screen.fill(colorFondo)							#rellena el fondo color negro

#Dibuja (estado 2) los bloques segun la lista de bloques formada por X0[] Y0[] y cantidad de bloques ("BLOQUES")
	for l in range(0,BLOQUES):
		Estado[X0[l],Y0[l]]=2


#Dibuja (estado 3) los bloques segun la lista de BALAS disparadas formada por X0Proyec[] Y0Proyec[] y cantidad de disparos ("CreaProyec")
#ademas les imprime un movimiento segun su velocidad VProyec[]
#Notese que antes de dibujarlas se fija si ya atravesaron las paredes (solo movimiento en x) y en tal caso las borra de la lista.
	
	if CreaProyec==0:
		pass
	else:
		for n in range(CreaProyec):
			imprime=True
			#COLISION DE LAS BALAS:
			X1Proyec=Velproyectil
			print(n, Velproyectil,  "aqui0")
			imprime2=False
			for i in range(1,Velproyectil):
				print(n, i, "aqui3")
				print(n)  
				try:
					if VProyec[n-1]>0:
						print(i)
						if Estado[X0Proyec[n-1]+i,Y0Proyec[n-1]]==2:
							print(X0Proyec[n-1]+i,Y0Proyec[n-1],VProyec[n-1], RadioExpBala,BLOQUES)
							BLOQUESant=BLOQUES
							BLOQUES=DESTBLOQUE(X0Proyec[n-1]+i,Y0Proyec[n-1],RadioExpBala,BLOQUES,0)
							BloquesDest=BloquesDest+BLOQUES-BLOQUESant
							X0Proyec.pop(n-1)
							Y0Proyec.pop(n-1)
							VProyec.pop(n-1)
							CreaProyec=CreaProyec-1
							print(n, "aqui3.1") 
							imprime=False
							imprime2=True
							break


					elif VProyec[n-1]<0:

						if Estado[X0Proyec[n-1]-i,Y0Proyec[n-1]]==2:
							print(X0Proyec[n-1]-i,Y0Proyec[n-1],VProyec[n-1], RadioExpBala,BLOQUES)
							BLOQUESant=BLOQUES
							BLOQUES=DESTBLOQUE(X0Proyec[n-1]-i,Y0Proyec[n-1], RadioExpBala,BLOQUES,0)
							BloquesDest=BloquesDest+BLOQUES-BLOQUESant
							X0Proyec.pop(n-1)
							Y0Proyec.pop(n-1)
							VProyec.pop(n-1)
							CreaProyec=CreaProyec-1
							print(n, "aqui3.2") 
							imprime=False
							imprime2=True
							break
				except IndexError:
					pass
			if imprime2==False:
				if X0Proyec[n-1]+VProyec[n-1]>=Ancho-2:
					print(n)  
					X0Proyec.pop(n-1)
					Y0Proyec.pop(n-1)
					VProyec.pop(n-1)
					CreaProyec=CreaProyec-1
					print(n, "aqui1")  
					imprime=False
					break
				if X0Proyec[n-1]+VProyec[n-1]<=0:
					X0Proyec.pop(n-1)
					Y0Proyec.pop(n-1)
					VProyec.pop(n-1)
					CreaProyec=CreaProyec-1
					print(n, "aqui2") 
					imprime=False
					break

			if imprime==True:
				X0Proyec[n-1]=X0Proyec[n-1]+VProyec[n-1]
				Estado[X0Proyec[n-1],Y0Proyec[n-1]]=3	
			else:
				n=n-1

			


	if ck3>0:

		if Estado[posicion[CuerMando],posicion[CuerMando+1]-(altopj+1)]==2:
			Quieto()
		else:
			MovUp()

		ck3=ck3-1
		if ck3==0:
			HoldmovTop=False

		if HoldmovRight==True:
			for i in range(0, altopj):
				if Estado[posicion[CuerMando]+1,posicion[CuerMando+1]-i]==2:
					BloqRight=True
				#if posicion[CuerMando]+1>=49:
				#	BloqRight=True

			if BloqRight==True:
				Quieto()
				BloqRight=False
			else:
				if posicion[CuerMando]+2>Ancho-2:
					Quieto()
				else:
					posicion[CuerMando]=posicion[CuerMando]+1
			ck1=ck1-1
		elif HoldmovLeft==True:
			for i in range(0, altopj):
				if Estado[posicion[CuerMando]-1,posicion[CuerMando+1]-i]==2:
					BloqLeft=True


			if BloqLeft==True:
				Quieto()
				BloqLeft=False
			else:
				if posicion[CuerMando]-2<0:
					Quieto()
				else:
					posicion[CuerMando]=posicion[CuerMando]-1
			ck2=ck2-1
	elif ck1>0:
		for i in range(0, altopj):
			if Estado[posicion[CuerMando]+1,posicion[CuerMando+1]-i]==2:
				BloqRight=True


		if BloqRight==True:
			Quieto()
			BloqRight=False
		else:
			if posicion[CuerMando]-2<0:
				Quieto()
			else:
				MovRight()
		ck1=ck1-1
	elif ck2>0:
		for i in range(0, altopj):
			if Estado[posicion[CuerMando]-1,posicion[CuerMando+1]-i]==2:
				BloqLeft=True


		if BloqLeft==True:
			Quieto()
			BloqLeft=False
		else:
			if posicion[CuerMando]-2<0:
				Quieto()
			else:
				MovLeft()
		ck2=ck2-1


#ESTO ES SI NO HAY MOVIMIENTO ALGUNO (else:), CAE HASTA EL PISO:
	else:

		if posicion[CuerMando+1]<49:		
			if Estado[posicion[CuerMando],posicion[CuerMando+1]+1]==0:
				posicion[CuerMando+1]=posicion[CuerMando+1]+1
				Quieto()
			else:
				Quieto()
		else:
			Quieto()



#  -   - -----------------------------------------------(3) explica hasta aca.  - Ver arriba


#  -   - -----------------------------------------------(4) explica desde aca.  - Ver arriba

	for y in range(0, NCelly):
		for x in range (0, NCellx):




			poly = [(int(x*dimCx)		,	 int(y*dimCy)), 
					(int((x+1)*dimCx)	,	 int(y*dimCy)),
					(int((x+1)*dimCx)	, 	int((y+1)*dimCy)), 
					(int((x)*dimCx)		, 	int((y+1)*dimCy)) ]
			

			if Estado[x,y]==0:
				pygame.draw.polygon(screen, (0, 0, 0), poly, 0)
			elif Estado[x,y]==3:
				pygame.draw.polygon(screen, (255, 0, 0), poly, 0)
			else:
				pygame.draw.polygon(screen, (255, 255, 255), poly, 0)
	

	if HoldmovRight==True:
		if ck1>0:
			pass
		else:	
			ck1=ck1+3
	elif HoldmovLeft==True:
		if ck2>0:
			pass
		else:	
			ck2=ck2+3


	rango=slice(0,11)

	txt=["X:", str(posicion[CuerMando]), "Y:",str(posicion[CuerMando+1]), "Disparos:",str(DispRealiz) , "Bloques Destruidos", str(BloquesDest)]
	lentxt=[2, 4, 2, 4, 6, 4, 10, 5]
	cantxt=len(txt)
	lent=30
	filas=1
	xtxt=[0]
	ytxt=[0]
	for i in range(0,cantxt):
		if i==0:
			pass
		else:
			lent=lent+lentxt[i-1]*12
		try:
			xtxt[i]=lent+int(i/2)*15
		except:
			xtxt.append(lent+int(i/2)*15)

		if xtxt[i]+50>=ancho:
			filas=1+int(xtxt[i]/ancho)
			xtxt[i]=xtxt[i]-ancho

		try:
			ytxt[i]=filas*15
		except:
			ytxt.append(filas*15)


	texto=[""]
	for i in range(0,cantxt-1):
		try:
			texto[i]=LabelSys1.render(txt[i],False, (225, 225, 225))
		except:	
			texto.append(LabelSys1.render(txt[i],False, (225, 225, 225)))

		#ventana.blit(texto[i], (xtxt[i], ytxt[i]))


# esto dibula todo lo seteado en la pantalla
	pygame.display.flip()    
 
 # demora 10ms el siguiente ciclo 
	pygame.time.wait(10)	

#arrancamos la programacion de eventos
	for event in pygame.event.get():		
			
			MouseClick= pygame.mouse.get_pressed()
			posX , posY = pygame.mouse.get_pos()
			print(MouseClick)
			print(posX)
			print(posY)
#
# "si apreto el click izquierdo"
			if MouseClick==(1,0,0):		#

				GORDO=GORDO0
				if BLOQUES<MAX_BLOQU:
					BLOQUES=CREABLOQUES(posX,posY,GORDO, BLOQUES)

#Si apreto click derecho:
			if MouseClick==(0,0,1):
				GORDO=2
				BLOQUES=DESTBLOQUE(posX,posY, GORDO,BLOQUES,1)

#si apreto la cruz de arriba
			if event.type == pygame.QUIT:
			    pygame.quit()
			    exit()

#programamos que pasa si se PRESIONA UNA TECLA (del teclado) :

			elif event.type == pygame.KEYDOWN:

	#si es la flecha para arriba :
				if event.key==K_UP:
					if HoldmovTop==False:
						HoldmovTop=True
						ck3=SALTO

	#si es la flecha para derecha :
				elif event.key==K_RIGHT:
					UltMov=1
					HoldmovRight=True


	#si es la flecha para izquierda :
				elif event.key == K_LEFT:
					UltMov=0
					HoldmovLeft=True

	#si es la W :
				elif event.key==119: #W   UP
					if HoldmovTop==False:
						HoldmovTop=True
						ck3=SALTO 

	#si es la D :
				elif event.key==100: #D   RIGHT
					UltMov=1
					HoldmovRight=True

	#si es la A :
				elif event.key==97: #A    LEFT
					UltMov=0
					HoldmovLeft=True

	#si es la FLECHA PARA ABAJO:
				elif event.key == K_DOWN:
					pass

	#si es la U :
				elif event.key==117: #U   						#w=119, a=97, s=115, d=100,
					pass

	#si es la Y :
				elif event.key==121: #Y
					pass

	#Si es la BARRA  ESPACIADORA:
				elif event.key==32:  #Barra espaciadora   (Disparos)

	#ACA SEGUN EL "ARMA" realizara una tarea.
	#en principio solo programamos para valor de aRMA=1.
					if aRMA==1:
						if disparo==False:
						#SI ES EL PRIMER DISPARO
							CreaProyec=1
							DispRealiz=DispRealiz+1
							X0Proyec[0]=posicion[CuerMando]
							Y0Proyec[0]=posicion[CuerMando+1]-5
							disparo=True
							if UltMov==0:	#LEFT
								VProyec[0]=Velproyectil*(-1)
								DisparoIzq()
							if UltMov==1:	#RIGHT
								VProyec[0]=Velproyectil
								DisparoDer()

						else:
							CreaProyec=CreaProyec+1
							DispRealiz=DispRealiz+1
							X0Proyec.append(posicion[CuerMando])
							Y0Proyec.append(posicion[CuerMando+1]-5)

							if UltMov==0:	#LEFT
								VProyec.append(Velproyectil*(-1))
								DisparoIzq()
							if UltMov==1:	#RIGHT
								VProyec.append(Velproyectil)
								DisparoDer()

					
#Programamos que pasa al levantar las flechas, solo para algunos casos.

			elif event.type == pygame.KEYUP:
				if event.key==K_RIGHT:
					HoldmovRight=False

				elif event.key == K_LEFT:
					HoldmovLeft=False

				if event.key==100:			#D  RIGHT
					UltMov=1
					HoldmovRight=False

				elif event.key == 97: 		#A  LEFT
					UltMov=0
					HoldmovLeft=False


	print(CreaProyec)
	print(BLOQUES)