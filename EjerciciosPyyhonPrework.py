1
cadena = "Python" + "Rocks"
print(cadena)
PythonRocks

2
cadena_espacio = "Python" + " " + "Rocks"
print(cadena_espacio)

3 *incluir espacios y puntuación en frase código para que aparezca correcto

nombre = "Caterina"
edad = "39"
frase = "Mi nombre es " + nombre + " y tengo " + edad + " años"
print(frase)  # Imprime: 'Mi nombre es Caterina y tengo 39 años'

4 
cadena = "Hola " * 5 
cadena = cadena.strip()
print(cadena)

5 frase = "Que la Fuerza te acompañe"
frase_modificada = frase.replace(" ", "_")
print(frase_modificada)
Que_la_Fuerza_te_acompañe

6
greeting = "Aloha"
name = "Chewbacca"
print(greeting+" "+name)
Aloha Chewbacca

7 
message_day = 'Bonjour'
message_night = 'Bonsoir'
print(message_day +' ' + message_night)

message = 'Buenos dias'
print(message)
message = 'Buenas noches'
print(message)

8

word = 'Hola Dr.'
name = 'Who'    
sentence = word + " " + name
print(sentence)
word ='Adios,Dr.'
print(sentence)

Hola Dr. Who
Hola Dr. Who




9
superheroe = 'Catwoman'
for letra in superheroe:
    print (letra)
hero = 'Catwoman'
for lettre in hero:
    print (lettre)
C
a
t
w
o
m
a
n


10
hero = 'Catwoman'
for lettre in hero:
    print (f"---{lettre}")

---C
---a
---t
---w
---o
---m
---a
---n

11

name = 'California'
line = ' '

for letter in name:
    line += letter
    print(line)

 C
 Ca
 Cal
 Cali
 Calif
 Califo
 Califor
 Californ
 Californi
 California

12

numeros = [1, 2, 3, 4, 5]

for numero in numeros:
    print(numero)

1
2
3
4
5


Opción con rango 

range (1,6)
for i in range (1,6):
    print(i)

13

superhero_active = True
if superhero_active:
    print (superhero_active)
    
True 

superhero_active = False
if superhero_active:
    print (superhero_active)
    

14

excited = True
sentence = 'code is fun'
if excited:
    print(sentence.upper())
else:
    print(sentence.lower())

CODE IS FUN

excited = False
sentence = 'code is fun'
if excited:
    print(sentence.upper())
else:
    print(sentence.lower())

code is fun


15

password = 'Abrakadabra'
access_level = 8

if password == 'Abrakadabra' and access_level > 5:
    print('Access granted')
else:
    print('Access denied')
    
Access granted

If 5 or Lower replies Access denied


16

characters = ['Lukas', 'Nika', 'Flor','Jerico']
for personaje in characters: 
    print(personaje)

Lukas
Nika
Flor
Jerico

17 Funcion Suma 
Pelis minutos duración 

durations = [93,120,178,132]

total_duration = sum(durations)
print(f"El total de minutos es: {total_duration}") 

 El total de minutos es: 523

18 & 19 
movies = ['Into the Wild', 'Inception', 'Big fish', 'Pulp Fiction']
titulos = " ".join(movies)
print(titulos)


Into the Wild Inception Big fish Pulp Fiction


titulos = " | ".join(movies)
print(titulos)

Into the Wild | Inception | Big fish | Pulp Fiction
