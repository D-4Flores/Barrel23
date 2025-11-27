# #string
# x= 'wasa'
# #integer
# edad = 23_000
# #float
# float = 3.1415
# #boolean
# boolean = True #true/ false
# #vacio
# y = None

# print(f'hola'+x)
# print(edad)

# #=====================================================0

# # x =input('ingrese un numero')

# # if (x % 2) == 0 :
# #     print('el numero es par')
# # #elif condicion: ...
# # else: 
# #     print('el numero es impar') 

# #=========================listas============================0

# frutas = ["wasa",2,15]

# frutas.append('aea')

# frutas.insert(0,'wa')

# verduras = ['queso', 'nqv']

# frutas.extend(verduras)

# print(frutas)

# eliminado = frutas.pop(0)

# print(frutas)

# print(eliminado)

# frutas.remove(2)

# print(frutas)
# frutas.reverse()
# print(frutas)

# frutas.sort()

# print(frutas)


#==========tupla======================>

tupla = (1,2,3,4)

print(tupla)

#==========Diccionario======================>

# persona = {
#     'nombre' : 'diego',
#     'edad' : 25,
#     'mascotas' : {
#         "perro":"cholin",
#         "gato" : "cholinsegundo"
#     } 
# }

# print(persona['mascotas']['perro'])


#==================bucles=========================><

listanueva = [1,2,3,4,5,6,7,8,9,10]

for i in listanueva:
    print(i)

i=0

while i < 5:
    print (i)
    i+1
    