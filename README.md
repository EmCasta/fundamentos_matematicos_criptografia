# Fundamentos Matemáticos de la Criptografía - 2C 2026
#### Dictada por Román Sasyk, FIUBA

### Información sobre la cursada (2C2026)
La materia consta de un parcialito opcional y un final obligatorio. El parcialito opcional tiene 4 ejercicios y permite sumar hasta 2 puntos a la nota del final. El final tiene alrededor de 7 ejercicios, y la nota mínima para aprobar es un 2 (porque el parcialito suma hasta 2 puntos a la nota del final).

Como no es necesario rendir el parcialito para aprobar la cursada, se exige un 75% de asistencia a las clases (presenciales en Paseo Colón).

En general es una materia bastante tranquila, aunque recomiendo ir manteniendo al día los temas teóricos para entender los contenidos clase a clase, ya que cuando se empieza con la matemática el profesor usa temas que se dieron en clases anteriores, y si no se está al día es fácil perderse. También recomiendo leer la bibliografía que recomienda el profe, es muy buena y él saca ejercicios de ahí (especialmente del Knospe).

### Resumen de cada clase
#### Clase 1

En la primera clase discutimos algunos métodos de encriptación antiguos, como el cifrado de Cesar, el de Vigenere, cifrados por sustitución y nomenclador, el telegrama de Zimmermann, con un poco de su matemática, y marcamos algunas de sus debilidades, ya que en esos esquemas de encriptación se ven muchas de las problemáticas que siguen siendo actuales cuando se quiere enviar mensajes seguros, y sus distintas estrategias de ataque y análisis de frecuencia.

Luego vimos el One Time Pad, con algo de su historia y usos, e intuitivamente vimos por qué es seguro si las llaves son elegidas al azar, pero técnicamente inviable.

Mencionamos el principio de Kerchoff. Y los conceptos de integridad, autenticidad, no repudiabilidad.

Algunos de los cifrados están mencionados en las páginas 1 a 10 del libro de Aumasson. También los capítulos 1.1 a 1.3 del libro de Paar son afines a cosas que vimos en la primera clase. 

Los temas históricos se pueden leer en el libro de Singh, (que no es necesario leer).
Los temas históricos, junto con su matemática, están detalladamente explicados en el libro de von zur Gathen, que vale la pena mirar. En particular en el capítulo C describe cómo es el análisis de frecuencia para atacar y descifrar el cifrado de Vigenere.

**Material opcional de esta clase:**

[Artículo sobre decriptación de mensajes de Mary Stuart](https://www.tandfonline.com/doi/epdf/10.1080/01611194.2022.2160677?needAccess=true)

#### Clase 2

En la clase 2 comenzamos explicando el funcionamiento de la máquina Enigma, 
y especialmente vimos sus sus vulnerabilidades, algunas de diseño, y otras de ingeniería social. Mi opinión es que es útil tener presente estas vulnerabilidades, ya que variantes de ellas siguen siendo vigentes en situaciones concretas de hoy en día.

Luego pasamos a ver la definición teórica de los esquemas de encriptación, y explicamos como se modelan los cifrados de Vigenere y Cesar en la terminología moderna. 
Luego vimos las definiciones y algunas de las demostraciones de los teoremas de Shannon: 

1) Que perfect secrecy es lo mismo que perfect indistinguishability,

2) Que el one time pad es perfectly secret (¡en mensajes de longitud fija!)

3) Que el tamaño del espacio de llaves debe ser igual o mayor que el espacio de mensajes para lograr perfect indistinguishability.

Mencionamos por arriba la paradoja del cumpleaños, (veremos en detalle más adelante cuando estudiemos funciones de hash, pero a los efectos de la clase, lo que dijimos es que NO es lo mismo reusar una llave (a sabiendas), que circunstancialmente, azarosamente nos toque la misma llave nuevamente).

Si lo pensábamos como que para elegir una llave metíamos todas las llaves en una bolsa y luego sin mirar sacábamos una llave, luego de usarla, debería volver a ponerse en la bolsa, en caso contrario, se filtra información, (por ejemplo, según el esquema, que tal llave, o tal ciphertext ya no puede volver a salir).

Mencionamos que los teoremas de Shannon no tienen en cuenta la capacidad computacional del adversario. Que desde 1980, las definiciones de seguridad tienen en cuenta el poder de computo del adversario y el tiempo disponible para realizar el ataque. Volveremos informalmente varias veces sobre este punto, pero ya pueden leer una primera aproximación del capitulo 2.3 de Knospe. Con más detalle y variantes prácticas está en capítulo 3 del libro de Aumasson.

Luego mencionamos modelos de ataque. De caja ciega (black box models):

a) COA 

b) KPA

c) CPA

d) CCA

En la clase 3 del miércoles 2/09, suspendida por el paro, hubiéramos mencionado los modelos de caja gris, que son los que operan con el esquema al nivel de dispositivo, como por ejemplo alterar el chip, escuchar el ruido del microprocesador, etc. (esto se puede leer en el capítulo 1 del libro de Aumasson)
Además, hubiéramos detallado un poco más los modelos de ataque, como juegos y desafíos, eso está en los capítulos 2.3, 2.4, 2.5, 2.6, 2.7 del libro de Knospe.


En general, Los temas de la clase 2 y 3  se pueden leer del libro de Knospe, capítulos 2.1 a 2.7, del capítulos 1 y 3 del libro de Aumasson, y de los capítulos 1 y 2 del libro de Katz y Lindell. Los tres libros son complementarios, así que no es que leerán las mismas cosas dichas de maneras diferentes.
Recomiendo fuertemente a quienes estén interesados profundamente en temas de criptografía, que lean estas referencias.

El estilo/temática de las clases 2 y 3, (que  mencioné que serían diferentes al estilo general de lo que sigue en el curso), es el estilo del libro de Katz-Lindell, que es también el estilo de los cursos de criptografía teórica, como el del MIT o Stanford que les pasé en las referencias. Nosotros, en nuestro curso, seguiremos más bien el enfoque un poco menos profundo (en ese aspecto) de los libros de Knospe y Paar, y el enfoque más informal pero cercano a la realidad del libro de Aumasson. 

#### Clase 4

En la clase 4 de criptografía del miércoles 09/09, comenzamos a ver teoría de números elemental. Por las dudas les menciono que a la Teoría de Números también se la llama Aritmética.

Primero explicamos por qué es deseable que los esquemas de encriptación estén fundamentados en la matemática. Mencionamos que AES, varios stream ciphers de uso actual como Salsa, Cha-Cha y Trivium, los esquemas de llave pública como RSA, Diffie-Hellmann y criptografía de curvas elípticas y la criptografía post cuántica, están todos basados en hechos de teoría de números.

Luego pasamos al pizarrón a explicar en detalle algoritmo de división, divisibilidad, números primos y que hay infinitos de ellos, máximo común divisor, algoritmo de Euclides extendido, y que el mcd(a:b)  es la menor combinación lineal entre a y b. Esto último es uno de los hechos fundamentales, super importante.
El ritmo de la clase fue lento adrede, para que se vayan acostumbrando a ver demostraciones matemáticas e ir entendiendo los pasos lógicos que construyen una teoría. 

Los temas de la clase de ayer se pueden ver de manera rápida (pero casi sin demostraciones) en el Capítulo 3.1 del libro de Knospe. Ese libro además va explicando los comandos en Sage para hacer este tipo de cuentas. SageMath es un programa open source, ideal para teoría de números computacional, de hecho es el programa que más usan quienes se dedican a este tema. El capítulo 0 del libro de Knospe tiene una introducción a Sage. 
La otra referencia que les recomiendo para los temas de la clase 3 son el capítulo 1.2 y 1.4 del libro de Hoffstein et.al. Este es más detallado y da las demostraciones. Además es un libro que fue escrito para estudiantes de grado.
Para ver estos temas en castellano, pero fuera del contexto de criptografía, pueden leer el capítulo 4 del [libro de Krick](https://cms.dm.uba.ar/depto/public/grado/fascgrado9.pdf) que a veces se usa en los cursos de álgebra 1 de la Facultad de Ciencias Exactas de la UBA.
Los temas de los capítulos 5 y 7 de ese libro también los veremos.

#### Clase 5

En clase volvimos a repasar el algoritmo de Euclides extendido. Esto nos da algunos de los hechos fundamentales de la teoría: cómo encontrar el MCD sin factorizar y cómo escribir

    ( a : b ) = ka + lb.

Vimos que ( a : b )  es la combinación lineal positiva más chica de a y b.

Además, vimos que, si p es primo y p | ab , entonces  p | a o p | b.

Luego pasamos a ver relaciones de equivalencia. Este tema está en el capítulo 1, definición 1.19, del libro de Knospe.

Un ejemplo paradigmático de relación de equivalencia es el de los aeropuertos. Dos aeropuertos están relacionados si se puede viajar de uno a otro, quizá haciendo escalas. Esto es análogo a lo que ocurre en un grafo: dos nodos están relacionados si hay un camino que une uno con el otro. Las componentes conexas son, entonces, las clases de equivalencia.

Vimos que toda relación de equivalencia da lugar a una partición, y viceversa.

Luego definimos la relación de congruencia (módulo n) en  Z:

    a ≡ b (mod n)

    si n | ( a - b ).

Los números {0,1,2,....,n-1} son representantes de las clases de equivalencia. El conjunto de estas clases de equivalencia se denota por Z/n Z.

Luego vimos cómo operar en Z/nZ. Además, vimos que la clase de equivalencia de un número a está representada por r_n(a), es decir, por el resto de dividir a por n.

Dijimos cómo sumar y cómo multiplicar. Al final del día, se trata de hacer las operaciones usuales de suma y producto y luego tomar el resto de dividir por n.

Vimos que Z/nZ es un grupo abeliano (la suma es conmutativa, hay neutro, la operacion es asociativa y hay inverso aditivo).

Por último, mencionamos que en Z/nZ, la tabla de multiplicar de un número "a" pasa por todo  Z/nZ si y solo si (a : n) = 1. Esto igual lo veremos con mucho detalle la próxima clase.

Estos temas están presentado de manera resumida en los capítulos 3.2 3.3 y la primera parte del capítulo 4.1 del libro de Knospe. También están de manera más pausada y detallada en los capítulos 1.2, 1.3 y 1.4 del libro de Hoffstein, Pipher y Silverman.

#### Clase 6

En la clase 6 de criptografía del miércoles 23 de septiembre seguimos viendo aritmética modular. En especial vimos la multiplicación en Z/nZ, e hicimos varias cuentas para tener algo más de intuición de cómo se opera en Z/nZ. 
Vimos que las unidades de Z/nZ, U(Z/nZ), o sea los elementos inversibles en Z/nZ,  son los números coprimos con n. Vimos que la cantidad de unidades, o sea el cardinal del conjunto U(Z/nZ) se llama phi (n) la función "fi"de Euler. Vimos que 
1) phi(p) = p - 1
2) phi(p^l)=p^l- p^{l-1}.
3) phi(ab)=phi(a)phi(b) si (a:b)=1,

Vimos que el algoritmo de Euclides extendido nos permite encontrar el inverso de una unidad, o sea dado a coprimo con n, encontramos c tal que  ac = 1 (mod n).

Vimos que las unidades forman un grupo, o sea si multiplicamos dos unidades, nos sigue quedando una unidad.
Vimos como exponenciar, (a mano, veremos técnicas mas rapidas para calcular potencias cuando veamos intercambio de llaves).

Luego vimos el Teorema de Euler (caso general del Pequeño Teorema de Fermat), y el Teorema Chino del Resto.

Si bien estos temas se consideran elementales y son muy antiguos, son la base y la escencia de la matemática que se usa para desarrollar esquemas criptográficos, (además de probabilidad, pero que típicamente se usa para demostrar que un esquema es seguro).

#### Clase 7
En la clase 7 de criptografía del miércoles 30 de septiembre vimos el teorema chino del resto, con su justificiación y ejemplos de como resolver. Luego vimos grupos, con varios ejemplos. 
En especial mencionamos el teorema de Lagrange, vimos que el orden de un elemento divide al orden del grupo, vimos grupos cíclicos y que los generadores del grupo cíclico Z/nZ son las unidades de Z/nZ.

#### Clase 8
En la clase  del miércoles 7 reinterpretamos el TCR y el teorema de Euler-Fermat en términos de grupos. Y mencionamos el teorema de estructura de grupos abelianos finitos. 

También vimos varios ejemplos de anillos, los mas relevantes para nuestro curso son los anillos de polinomios K[X], y Z/nZ.
Luego vimos cuerpos y ejemplos de extensiones de cuerpos. Vimos que si E es una extension de F, entonces E es un F-espacio vectorial.

#### Clase 9

En la clase del miércoles 14/10 comenzamos a ver cuerpos finitos, y algo de polinomios. El objetivo es construir cuerpos finitos de tamaño p^r, que usaremos en varios esquemas de encriptación. Si avanzamos a buen ritmo, la clase que viene será la última de matemática abstracta y luego comenzaríamos a dar las aplicaciones de todo lo que hemos ido viendo.

Vimos que los cuerpos finitos tienen características prima, que todo cuerpo finito K tiene como subcuerpo a F_p (que es la forma que llamaremos de ahora en más al cuerpo Z/pZ) para un (único) primo p. Vimos por eso que K tiene tamaño p^r con r= [K:F_p] (lo que llamamos el grado de la extensión). En particular no puede haber cuerpos de 6, 10 o 12 elementos (cada uno de estos números tiene dos o más divisores primos diferentes). Anticipamos que para cada primo p y cada r natural, hay un único cuerpo de tamaño p^r , (que se llamará F_{p^r}).

A estos cuerpos finitos se los llama también cuerpos de Galois, o cuerpos galoisianos, o Galois Fields, y la notación a veces es GF(p^{r}), por ejemplo Knospe usa esta notación.
El nombre es en homage al matemático frances de principios del siglo XIX Evariste Galois.

Vimos que los polinomios en un cuerpo K, se comportan como Z, 
o sea hay algoritmo de división, divisibilidad, mcd, algoritmo de Euclides extendido, y que el mcd entre f y g , o sea (f:g) es el polinomio mónico de grado mínimo que es combinación de f y g (donde los coeficientes son polinomios) o sea ( f : g ) = k.f + h.g con k, h polinomios en K[X] .
Lo que controla y permite que todo esto se pueda hacer es el grado del polinomio.
