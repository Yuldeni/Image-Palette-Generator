import numpy as np
from PIL import Image

imagen = "colores.png" #Dirección de la imagen (en archivo)

my_img = Image.open(imagen).convert("RGB") #Quita la transparencia del último canal
img_array = np.array(my_img) #Crea matriz de los colores de la imagen.

#Dimensiones de la imagen
print(f"Tu imagen tiene dimensiones: {img_array.shape}\n")

class Color:
    '''Cada pixel tiene dos atributos: el color en código RGB y sus repeticiones dentro de la imagen.'''
    def __init__(self, tuple):
        self.color = tuple
        self.count = 1

def get_colors(img_array):
    '''Obtiene los colores de la imagen en código RGB, y actualiza su cuenta conforme se van obteniendo'''
    #Lista que guarda todos los colores como objetos
    colors = []

    #Recorre todos los pixeles de la imagen
    for i in range(0, img_array.shape[0]):
        for j in range(0, img_array.shape[1]):
            #Obtiene pixel actual, con los 3 valores RGB
            actual_color = img_array[i,j,:]

            #Se guarda primer color
            if len(colors) == 0:
                colors.append(Color(actual_color))

            #Guarda todos los siguientes colores
            elif len(colors) >= 1:
                llego_al_final = True

                #Compara todos los elementos en la lista de colores existentes con el elemento actual
                for element in colors:
                    bolones = (actual_color == element.color)

                    #Si todos los elementos son iguales (True), significa que es el mismo color
                    if all(bolones): 
                        element.count += 1 #Se actualiza su cuenta
                        llego_al_final = False #Se indica que no se recorrió toda la lista
                        break #Rompe el ciclo, porque si ya fue igual a alguno, no se va a agregar.
                
                #Solo si se recorrió toda la lista, se agrega el elemento actual.
                if llego_al_final:
                    colors.append(Color(actual_color))
    
    #Al terminar, devuelve la lista de colores de la imagen
    return colors

# Obtiene la lista de colores        
colors = get_colors(img_array)

# Ordena la lista de colores de mayor a menor por su cuenta (colores más repetidos). Y obtiene los primeros 10
top10_colors = sorted(colors, key=lambda c:c.count, reverse=True)[:10]

#Imprime los 10 colores más repetidos
for element in top10_colors:
    print(f"Color: {element.color}, tiene {element.count} pixeles en la imagen.")

