# Fundamentos Matemáticos de la Criptografía
### Dictada por Román Sasyk, en FIUBA

## Información sobre la cursada (2C2026)
La materia consta de un parcialito opcional y un final obligatorio. El parcialito opcional tiene 4 ejercicios y permite sumar hasta 2 puntos a la nota del final. El final tiene alrededor de 7 ejercicios, y la nota mínima para aprobar es un 2 (porque el parcialito suma hasta 2 puntos a la nota del final).

Como no es necesario rendir el parcialito para aprobar la cursada, se exige un 75% de asistencia a las clases (presenciales en Paseo Colón).

En general es una materia bastante tranquila, aunque recomiendo ir manteniendo al día los temas teóricos para entender los contenidos clase a clase, ya que si no se está al día es fácil perderse. También recomiendo leer la bibliografía que recomienda el profe, es muy buena y él saca ejercicios de ahí (especialmente del Knospe).

## Correr SageMath

Algunos ejercicios (opcionales) de las guías, y el libro de Knospe, usan el software [SageMath](https://www.sagemath.org/), un sistema algebraico computacional construido sobre librerías matemáticas como NumPy y SymPy, que está basado en Python. Es bastante utilizado en criptografía.

Hice una imagen de Docker para poder correrlo (la imagen oficial de SageMath existe pero me dio muchos problemas para correrla, también me dio problemas instalar el software localmente en mi máquina). 

Para construir la imagen, ir a la carpeta `sage` y correr:

```bash
./sage-build
```

Luego para correr un archivo de extensión `.sage` hice un pequeño script, `sage-cli`:

- Para correr la CLI de `sage` en modo interactivo:
    ```bash
    ./sage-cli
    ```
- Para correr un archivo `.sage`:
    ```bash
    ./sage-cli <nombre-archivo>
    ```
Por supuesto, es necesario tener instalados Docker y bash (y preferentemente correr Linux nativo).

## Resumen de cada clase
### Clase 1

En la primera clase discutimos algunos métodos de encriptación antiguos, como el cifrado de Cesar, el de Vigenere, cifrados por sustitución y nomenclador, el telegrama de Zimmermann, con un poco de su matemática, y marcamos algunas de sus debilidades, ya que en esos esquemas de encriptación se ven muchas de las problemáticas que siguen siendo actuales cuando se quiere enviar mensajes seguros, y sus distintas estrategias de ataque y análisis de frecuencia.

Luego vimos el One Time Pad, con algo de su historia y usos, e intuitivamente vimos por qué es seguro si las llaves son elegidas al azar, pero técnicamente inviable.

Mencionamos el principio de Kerchoff. Y los conceptos de integridad, autenticidad, no repudiabilidad.

Algunos de los cifrados están mencionados en las páginas 1 a 10 del libro de Aumasson. También los capítulos 1.1 a 1.3 del libro de Paar son afines a cosas que vimos en la primera clase. 

Los temas históricos se pueden leer en el libro de Singh, (que no es necesario leer).
Los temas históricos, junto con su matemática, están detalladamente explicados en el libro de von zur Gathen, que vale la pena mirar. En particular en el capítulo C describe cómo es el análisis de frecuencia para atacar y descifrar el cifrado de Vigenere.

**Material opcional de esta clase:**

[Artículo sobre decriptación de mensajes de Mary Stuart](https://www.tandfonline.com/doi/epdf/10.1080/01611194.2022.2160677?needAccess=true)

### Clase 2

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

### Clase 4

En la clase 4 de criptografía del miércoles 09/09, comenzamos a ver teoría de números elemental. Por las dudas les menciono que a la Teoría de Números también se la llama Aritmética.

Primero explicamos por qué es deseable que los esquemas de encriptación estén fundamentados en la matemática. Mencionamos que AES, varios stream ciphers de uso actual como Salsa, Cha-Cha y Trivium, los esquemas de llave pública como RSA, Diffie-Hellmann y criptografía de curvas elípticas y la criptografía post cuántica, están todos basados en hechos de teoría de números.

Luego pasamos al pizarrón a explicar en detalle algoritmo de división, divisibilidad, números primos y que hay infinitos de ellos, máximo común divisor, algoritmo de Euclides extendido, y que el $mcd(a:b)$  es la menor combinación lineal entre $a$ y $b$. Esto último es uno de los hechos fundamentales, super importante.
El ritmo de la clase fue lento adrede, para que se vayan acostumbrando a ver demostraciones matemáticas e ir entendiendo los pasos lógicos que construyen una teoría. 

Los temas de la clase de ayer se pueden ver de manera rápida (pero casi sin demostraciones) en el Capítulo 3.1 del libro de Knospe. Ese libro además va explicando los comandos en Sage para hacer este tipo de cuentas. SageMath es un programa open source, ideal para teoría de números computacional, de hecho es el programa que más usan quienes se dedican a este tema. El capítulo 0 del libro de Knospe tiene una introducción a Sage. 
La otra referencia que les recomiendo para los temas de la clase 3 son el capítulo 1.2 y 1.4 del libro de Hoffstein et.al. Este es más detallado y da las demostraciones. Además es un libro que fue escrito para estudiantes de grado.
Para ver estos temas en castellano, pero fuera del contexto de criptografía, pueden leer el capítulo 4 del [libro de Krick](https://cms.dm.uba.ar/depto/public/grado/fascgrado9.pdf) que a veces se usa en los cursos de álgebra 1 de la Facultad de Ciencias Exactas de la UBA.
Los temas de los capítulos 5 y 7 de ese libro también los veremos.

### Clase 5

En clase volvimos a repasar el algoritmo de Euclides extendido. Esto nos da algunos de los hechos fundamentales de la teoría: cómo encontrar el MCD sin factorizar y cómo escribir:

$$( a : b ) = ka + lb$$

Vimos que $( a : b )$  es la combinación lineal positiva más chica de $a$ y $b$.

Además, vimos que, si $p$ es primo y $p \mid ab$ , entonces  $p \mid a$ o $p \mid b$.

Luego pasamos a ver relaciones de equivalencia. Este tema está en el capítulo 1, definición 1.19, del libro de Knospe.

Un ejemplo paradigmático de relación de equivalencia es el de los aeropuertos. Dos aeropuertos están relacionados si se puede viajar de uno a otro, quizá haciendo escalas. Esto es análogo a lo que ocurre en un grafo: dos nodos están relacionados si hay un camino que une uno con el otro. Las componentes conexas son, entonces, las clases de equivalencia.

Vimos que toda relación de equivalencia da lugar a una partición, y viceversa.

Luego definimos la relación de congruencia (módulo $n$) en  $\mathbb{Z}$:

```math
a ≡ b \mod n\\


\text{si  }\: n | ( a - b )
```

Los números $\{0,1,2,....,n-1\}$ son representantes de las clases de equivalencia. El conjunto de estas clases de equivalencia se denota por $\mathbb{Z}\_{/n \mathbb{Z}}$.

Luego vimos cómo operar en $\mathbb{Z}\_{/n \mathbb{Z}}$. Además, vimos que la clase de equivalencia de un número a está representada por $r_n(a)$, es decir, por el resto de dividir $a$ por $n$.

Dijimos cómo sumar y cómo multiplicar. Al final del día, se trata de hacer las operaciones usuales de suma y producto y luego tomar el resto de dividir por $n$.

Vimos que $\mathbb{Z}\_{/n \mathbb{Z}}$ es un grupo abeliano (la suma es conmutativa, hay neutro, la operacion es asociativa y hay inverso aditivo).

Por último, mencionamos que en $\mathbb{Z}\_{/n \mathbb{Z}}$, la tabla de multiplicar de un número $"a"$ pasa por todo  $\mathbb{Z}\_{/n \mathbb{Z}}$ si y solo si $(a : n) = 1$. Esto igual lo veremos con mucho detalle la próxima clase.

Estos temas están presentado de manera resumida en los capítulos 3.2 3.3 y la primera parte del capítulo 4.1 del libro de Knospe. También están de manera más pausada y detallada en los capítulos 1.2, 1.3 y 1.4 del libro de Hoffstein, Pipher y Silverman.

### Clase 6

En la clase 6 de criptografía del miércoles 23 de septiembre seguimos viendo aritmética modular. En especial vimos la multiplicación en $\mathbb{Z}\_{/n \mathbb{Z}}$, e hicimos varias cuentas para tener algo más de intuición de cómo se opera en $\mathbb{Z}\_{/n \mathbb{Z}}$. 
Vimos que las unidades de $\mathbb{Z}\_{/n \mathbb{Z}}$, $\mathcal{U}(\mathbb{Z}\_{/n \mathbb{Z}})$, o sea los elementos inversibles en $\mathbb{Z}\_{/n \mathbb{Z}}$,  son los números coprimos con $n$. Vimos que la cantidad de unidades, o sea el cardinal del conjunto $\mathcal{U}(\mathbb{Z}\_{/n \mathbb{Z}})$ se llama $\varphi (n)$ la función "fi"de Euler. Vimos que :
1) $\varphi(p) = p - 1$
2) $\varphi(p^l)=p^l- p^{l-1}$.
3) $\varphi(ab)=\varphi(a)\varphi(b) \text{ si } (a:b)=1$

Vimos que el algoritmo de Euclides extendido nos permite encontrar el inverso de una unidad, o sea dado a coprimo con $n$, encontramos $c$ tal que  $ac = 1 \mod n$.

Vimos que las unidades forman un grupo, o sea si multiplicamos dos unidades, nos sigue quedando una unidad.

Vimos como exponenciar, (a mano, veremos técnicas mas rapidas para calcular potencias cuando veamos intercambio de llaves).

Luego vimos el Teorema de Euler (caso general del Pequeño Teorema de Fermat), y el Teorema Chino del Resto.

Si bien estos temas se consideran elementales y son muy antiguos, son la base y la escencia de la matemática que se usa para desarrollar esquemas criptográficos, (además de probabilidad, pero que típicamente se usa para demostrar que un esquema es seguro).

### Clase 7
En la clase 7 de criptografía del miércoles 30 de septiembre vimos el teorema chino del resto, con su justificiación y ejemplos de como resolver. Luego vimos grupos, con varios ejemplos. 
En especial mencionamos el teorema de Lagrange, vimos que el orden de un elemento divide al orden del grupo, vimos grupos cíclicos y que los generadores del grupo cíclico $\mathbb{Z}\_{/n \mathbb{Z}}$ son las unidades de $\mathbb{Z}\_{/n \mathbb{Z}}$.

### Clase 8
En la clase  del miércoles 7 reinterpretamos el TCR y el teorema de Euler-Fermat en términos de grupos. Y mencionamos el teorema de estructura de grupos abelianos finitos. 

También vimos varios ejemplos de anillos, los mas relevantes para nuestro curso son los anillos de polinomios $K[X]$, y $\mathbb{Z}\_{/n \mathbb{Z}}$.
Luego vimos cuerpos y ejemplos de extensiones de cuerpos. Vimos que si $E$ es una extension de $F$, entonces $E$ es un $F$-espacio vectorial.

### Clase 9

En la clase del miércoles 14/10 comenzamos a ver cuerpos finitos, y algo de polinomios. El objetivo es construir cuerpos finitos de tamaño $p^r$, que usaremos en varios esquemas de encriptación. Si avanzamos a buen ritmo, la clase que viene será la última de matemática abstracta y luego comenzaríamos a dar las aplicaciones de todo lo que hemos ido viendo.

Vimos que los cuerpos finitos tienen características prima, que todo cuerpo finito $K$ tiene como subcuerpo a $F_p$ (que es la forma que llamaremos de ahora en más al cuerpo $\mathbb{Z}\_{/p \mathbb{Z}}$) para un (único) primo $p$. Vimos por eso que $K$ tiene tamaño $p^r$ con $r= [K:F_p]$ (lo que llamamos el grado de la extensión). En particular no puede haber cuerpos de 6, 10 o 12 elementos (cada uno de estos números tiene dos o más divisores primos diferentes). Anticipamos que para cada primo $p$ y cada $r$ natural, hay un único cuerpo de tamaño $p^r$ , (que se llamará $F_{p^r}$).

A estos cuerpos finitos se los llama también cuerpos de Galois, o cuerpos galoisianos, o Galois Fields, y la notación a veces es $GF(p^{r})$, por ejemplo Knospe usa esta notación.
El nombre es en homage al matemático frances de principios del siglo XIX Evariste Galois.

Vimos que los polinomios en un cuerpo $K$, se comportan como $\mathbb{Z}$, 
o sea hay algoritmo de división, divisibilidad, mcd, algoritmo de Euclides extendido, y que el mcd entre f y g , o sea $(f:g)$ es el polinomio mónico de grado mínimo que es combinación de $f$ y $g$ (donde los coeficientes son polinomios) o sea $( f : g ) = kf + hg$ con $k$, $h$ polinomios en $K[X] $.
Lo que controla y permite que todo esto se pueda hacer es el grado del polinomio.

### Clase 10

En las últimas dos clases  vimos  $K[X]$, el anillo de polinomios en un cuerpo $K$. El grado del polinomio es lo que nos permite hacer algoritmo de división, y algoritmo de Euclides y encontrar el máximo común divisor entre dos polinomios. 

Vimos que los polinomios irreducibles son como los bloques constructivos (átomos) en $K[X]$, análogos a los números primos en $\mathbb{Z}$. De hecho, similar al teorema fundamental de la aritmética, resulta que todo polinomio es producto de polinomios irreducibles, (y de manera única). Vimos que en el anillo de polinomios $K[X]$ ser irreducible y ser primo es lo mismo (en anillos más generales esto no es cierto, y eso acarrea una dificultad técnica grande) 

Luego recordamos que se pasa de los números reales $\mathbb{R}$ a los complejos $\mathbb{C}$ agregando el símbolo $i$, que es una raíz del polinomio $X^2+1$. O sea $\mathbb{C}=\mathbb{R}[i]$. Lo milagroso es que el agregado del símbolo $i$ alcanza para encontrar raíces de todo polinomio en $\mathbb{R}[X]$. Esto es lo que se conoce como el teorema fundamental del álgebra, (el enunciado preciso dice que todo polinomio de grado $n$ con coeficientes reales, tiene una raíz compleja, (y luego se deduce que tiene $n$ raíces, si admitidos repeticiones como en el caso $(X^2+1)^2$ ).

Vimos que si hacemos algo parecido con el polinomio irreducible en $\mathbb{Q}[X]$, $X^3-2$, o sea si a $\mathbb{Q}$ le agregamos una raiz real $\alpha$ ($\alpha$=la raiz cubica de 2), resulta que $\mathbb{Q}[\alpha]$ es un cuerpo que contiene a $\mathbb{Q}$, que la extensión es de grado 3, pero $\mathbb{Q}[\alpha]$ no da ni todos los números reales, y ni siquiera tiene a las otras dos raices complejas de $X^3-2$. ( O sea, es super diferente al caso de $X^2+1$ en $\mathbb{R}[X]$. )

Estos dos ejemplos sirvieron para motivar dos cosas:

1) Que para construir cuerpos, (recuerden que teníamos muy pocos ejemplos de cuerpos), una posible estrategia es agregar raíces de polinomios irreducibles.
2) Que para agregar, lo que agregamos tiene que estar en algun lado. 

El problema es que por ejemplo el polinomio $f =  X^2+X+1$ es irreducible en $F_2[X]$ y si a $F_2$ le queremos agregar de prepo una raíz de $f$, en principio no tenemos de donde sacarla (o sea a priori no hay una especie de conjunto números complejos dando vueltas).

Para resolver esto, hicimos una construcción que a primera vista parece rebuscada y abstracta, pero con meditación se vuelve natural, y que además es 100% concreta, como lo vimos en un ejemplo. Paso a resumir la construcción, que es en verdad idéntica a como se construye $\mathbb{Z}\_{/n \mathbb{Z}}$:

Tomamos un polinomio en $f$ en $K[X]$ de grado $n$ y definimos una relación de equivalencia en $K[X]$: dos polinomios $g$, $h$ en $K[X]$ son equivalentes si $f$ divide a $(g-h)$.
Al conjunto de clases de equivalencia lo llamamos $K[X]/f$ y vimos que un sistema de representantes son todos los polinomios de grado menor a $n$.
Al igual que en $\mathbb{Z}\_{/n \mathbb{Z}}$ , $K[X]/f$ es un anillo, con la suma usual de polinimios y con el producto $gh$ := resto de dividir $gh$ por $f$.

(Esto último dice que si $f$ tiene grado $n$, el producto de $gh$ tiene grado menor a $n$, (e incluso podría ser el polinomio cero))

El hecho crucial es que $f$ es irreducible si y solo si $K[X]/f$ es un cuerpo. (es análogo a $n$ es primo si y solo si que $\mathbb{Z}\_{/n\mathbb{Z}}$ es cuerpo, de hecho la demostración es la misma en ambos casos, usa que el algoritmo de Euclides implica que el máximo común divisor es combinación "lineal").

Además  si $f$ es irreducible,  $K[X]/f$ es una extension de $K$ de grado $\deg(f)$. Esto es porque una base de $K[X]/f$ como $K$ espacio vectorial es 
$\{ 1,X,X^2, ....X^{n-1} \}$.
En particular, la conclusion es que si $K =F_p$, el cuerpo finito con $p$ elementos y $f$ es irreducible, entonces $K[X]/f$ tiene tamaño $p^n$. Por lo que para encontrar cuerpos de tamaño $p^n$, solo haría falta justificar que en $F_p[X]$ hay polinomios irreducibles de grado $n$. 


Por último vimos que  si $f$ en $K[X]$ es irreducible, el mismo polinomio $f$, pero ahora visto como en la indeterminada $Y$, tiene una raíz en el cuerpo $K[X]/f$.  De hecho la raíz es $X$. Esta es la manera de agregar raíces (casi a partir de la nada misma!!!) . La primera (y segunda) vez que uno ve esto, puede llegar a sentir que le va a explotar a cabeza. Sin embargo, en ejemplos en cuerpos finitos se puede ver que al final esto es re-contra concreto, y que además sin esta teoría, sería casi imposible hacer una tabla de multiplicar para obtener un cuerpo.

También dijimos qué significa "cuerpo de descomposición de un polinomio $f$",  y dijimos que haciendo la construcción anterior, de $K[X]/f$ (quizá varias veces) siempre existe cuerpo de descomposición. (esto en ingles se dice *Splitting Field*).

### Clase 11

La clase del miércoles 28 de octubre 2026 (casi que) terminamos de ver los temas de cuerpos finitos.

Primero vimos que  si $f$ en $K[X]$ es irreducible, el mismo polinomio $f$, pero ahora visto como en la indeterminada $Y$, tiene una raíz en el cuerpo $K[X]/f$.  De hecho la raíz es $X$. Esta es la manera de agregar raíces casi a partir de la nada misma!!!) . La primera (y segunda) vez que uno ve esto, puede llegar a sentir que le va a explotar a cabeza. Sin embargo, en ejemplos en cuerpos finitos se puede ver que al final esto es re-contra concreto, y que además sin esta teoría, sería casi imposible hacer una tabla de multiplicar para obtener un cuerpo.

Luego dijimos qué significa cuerpo de descomposición de un polinomio $f$,  y dijimos que haciendo la construcción anterior, de $K[X]/f$ (quizá varias veces) siempre existe cuerpo de descomposición. (esto en ingles se dice *Splitting Field*).

Luego vimos que si existiera un cuerpo finito de $q=p^r$ elementos, todos sus elementos serían raíces del polinomio $X^q-X$. (la justificación de esto es el idéntica a la del teorema de Euler-Fermat).

Eso diría, en términos matemáticos, que todos los cuerpos de q elementos son isomorfos, y son el cuerpo de descomposición del polinomio $X^q-X$ (en criollo, significa que hay un solo cuerpo de $q=p^r$ elementos, aunque lo podríamos representar de distintas maneras)
El uso del condicional en la oracíones anteriores se debe a que hasta ese momento no sabíamos que existía tal cuerpo. El remate para justificar su existencia fue cuando vimos que el conjunto de raices de $X^q-X$ es un cuerpo. El hecho fundamental que permite hacer esto ultimo es el morfismo de Frobenius, que dice que en un cuerpo de caracteristica $p$, si $q=p^r$ entonces, $(a+b)^q=a^q + b^q$. (esto sale de que los coeficientes del binomio de Newton son números combinatorios, todos divisibles por $p$, y por ende son cero en un cuerpo de característica $p$).

También repasamos el polinomio derivado, que se calcula como en análisis, pero en cuerpos finitos pasan cosas "raras, pero buenas", por ejemplo el polinomio $X^p-1$ tiene grado $p$, pero su derivada da cero en $F_p[X]$.
Vimos que el polinomio derivado sirve para detectar multiplicidad de raíces y lo usamos para decir que el polinomio $X^q-X$ tiene todas sus raíces simples (o sea, tiene $q$ raíces, todas diferentes en alguna extensión de $F_p$). 

En la parte final de la clase empezamos a ver criptografía simétrica, o de llave privada, que se divide en dos tipos, stream ciphers y block ciphers. Nos focalizamos en el primer tipo.

En los stream ciphers se encripta bit a bit. Notamos que la única forma balanceada de encriptar un bit es haciendo un X-OR con otro bit aleatorio. (recordar que x-or es suma en $Z/2Z$). 

El principal problema teórico y práctico de los stream ciphers es como generar tiras (keyStreams) de bits aleatorios. En ese sentido los stream ciphers son muy parecidos al One Time Pad. si $m$ es un mensaje de longitud $l$, y $k$ es llave de longitud $k$, la encriptación es $c= m\oplus k$ (el más es el x-or, bit a bit). Y la decriptación es $m=c\oplus k$ (o sea, Alice y bob tienen la misma llave y el algoritmo de encriptación es el mismo que el de decriptación).

Luego discutimos que la aleatoriedad pura es dudosa de que exista, que en caso de existir, o sea creer que ciertos fenómenos físicos son aleatorios, la aleatoriedad pura sería costosa y lenta de generar.  mencionaremos al extractor de von Neumann, que es un procedimiento al que a partir de una tira de bits aleatoria (pensemos una medición de un fenómeno aleatorio), nos da una tira de bits aleatoria, sin sesgo (unbias), (algo de esto está en la sección 1.5 del libro de Knospe, pg 23 y 24).

Además vimos que la aleatoriedad pura, así de una no sería útil en criptografía, ya que si Alice generara una tira aleatoria de bits, $k$, para usar como llave en un stream cipher, Bob no tiene forma de generar la misma tira de bits $k$ para descifrar. (Bah, la única forma sería que Alice le pasara a Bob su tira aleatoria de antemano, como en el one time pad, y ya vimos que eso es inviable, salvo en casos contados con los dedos de la mano, como era la comunicación del presidente de USA con el de la URSS).

De ahí viene una necesidad de generar números (o bits), o tiras de números (o bits)  pseudo aleatorios. Mencionamos que pseudo aleatoriedad es muy usada en aplicaciones, y es muy anterior a criptografía. Por ejemplo en los métodos Monte Carlo. En esos casos uno quiere generar tiras de bits, que parezcan aleatorios, (o sea que pasen ciertos test estadísticos, como por ejemplo la cantidad de ceros es la misma que la de unos, y que cualquier patron de longitud l aparezca con la misma frecuencia, o sea 00, 01, 11, 10 deberían aparecer la misma cantidad de veces, y así siguiendo). En estos casos, uno lo que busca es una aleatoriedad controlada, que por ejemplo sirva para volver a reproducir un experimento).

Mencionamos que esto no es suficiente en criptografía, porque en este tema además de pasar los test estadísticos no debe poder inferirse el próximo bit en la tira, a partir de los bits anteriores. Por ejemplo el algoritmo de generar números pseudo aleatorios en ANSI C es un algoritmo de la forma 
$k_{i+1}=a k_i + b \mod m$ . Acá $a$, $b$, $m$ son fijos y conocidos, y entonces a partir de conocer un $k_i$, se conocen todos los siguientes, y los anteriores también! 

Mencionamos por ahora por arriba ciertos stream ciphers, como a5/1, Trivium, Salsa y Cha Cha. Explicamos que los stream ciphers son muy usados en telefonía, pero que hasta no hace tanto, no eran tan populares, por el mero hecho de que los que habían, se los creía que ya habían sido crackeados por distintas gobiernos. Esto comenzó a cambiar recién alrededor del 2010, con la competencia e-STREAMS.

La clase que viene veremos formas de generar números pseudoaleatorios criptográficamente seguras y algunos de los stream ciphers que mencioné recién. De ahora en más, las clases no tendrán tanto énfasis en la matemática y uno puede entender en lineas generales lo que sigue, sin haber aun dominado los temas de teoría de números de las últimas cases.  

### Clase 12

En la clase 11 de criptografía, del miércoles 4 de octubre, comenzamos dando la definición teórica de un "generador de números pseudo-aleatorios" PRNG (que sea criptograficamente segura). Esto es la definición 3.14 del libro de Katz y Lindell. 

La interpretamos como que un adversario con recursos computacionales finitos (o sea, vida real) no puede distinguir entre una tira $r$ de $l(n)$ bits elegida al azar de una tira $G(s)$ de $l(n)$ bits obtenida del algoritmo determinístico $G$, donde $s$ es una tira de $n$ bits elegida al azar. Recordar que $n$ es muchísimo más chico que $l(n)$, que $n$ se llama el parámetro de seguridad (que típicamente será la longitud de la llave o Seed) y que $l(n)$ se llama el factor de expansión de $G$.

Dijimos que no se sabe si existe un PRNG (según la definición 3.14) aunque se cree que existe, y que su existencia está ligada a la solución de muchos otros problemas de complejidad (*complexity in theoretical computer sciences*).

Luego mencionamos el algoritmo BBS (Blum, Blum, Shub) de 1986 que usa reciprocidad cuadrática:  a partir de $M=pq$  con $p, q$ primos, ambos congruentes a $3 \mod 4$, se define la sucesión recursiva
```math
S_{n+1} = (S_n)^2 \mod M
```
la tira de bits para usar en el stream cipher es (por ejemplo) el último bit de $S_n$, o sea la paridad de sucesión. (el inconveniente práctico de BBS es que si bien los $S_n$ son largos, (de longitud igual a la longitud de $M$), solo se usa un bit de cada $S_n4 para encriptar, esto obviamente es ineficiente (piensen que el ejemplo lineal y que los LFSR usan todos los bits para encriptar). Mencionamos que el algoritmo BBS es criptográficamente seguro si y solo si el problema de factorizar es computacionalmente difícil.

Discutimos también por qué, a pesar de una primera reacción reacia, es sensato y deseado que la seguridad de un esquema de encriptación se lo emparente con un problema más conocido y estudiado, y que como ese problema conocido no fue aun resuelto se lo considera difícil, y por ende al esquema criptográfico se lo considera seguro. El problema de factorizar es posiblemente el problema más importante en criptográfía y en teoría de números aplicada.

(A la vez, mi experiencia es que algunos problemas que se creen difíciles, no se los estudia porque se dice que son difíciles, hasta que algún día, alguien que viene de la nada lo resuelve: Ejemplos, la versión de la Twin Prime Conjecture que resolvió Zhang en 2013, y el paper famoso PRIMES ARE IN P de 2005, de tres indios, dos de ellos estudiantes de licenciatura en computación, que mencionaremos más adelante en nuestro curso). Sin embargo creo que el problema de factorizar es cada vez más escudriñado y por gente muy buena.

El libro de Katz y Lindell es super interesante para aprender criptografía teórica y es el libro que se usa mucho en los cursos de doctorado de criptográfica en Estados Unidos. Más o menos, nosotros vimos en nuestro curso, pero con mucho menos rigor y detalle, los capítulos 1, 2, y 3.1, 3.2 y 3.3. (la contra es que teoría de números no está desarrollado en este libro). Para complementar/profundizar la clase 10 les recomiendo leer los capítulos 3.3.1 y 3.3.2. 

Luego pasamos a ver LFSR (linear feedback shift registers). En matemática esto se lo puede llamar recurrencia lineal.

Los LFSR son circuitos eléctricos económicos y simples, que producen tiras de bits larguísimas, y muy rápido, a un costo mínimo de cirtuitería, electricidad, y superficie.

Recordamos que un flip-flop es un circuito electrónico, que es la unidad básica de almacenamiento. Es un dispositivo que almacena un bit, y que  tiene una entrada, una salida y (una entrada para) un reloj. Lo que le entra (0 o 1)  lo almacena, y lo larga a la salida con cada tick del reloj. La entrada permite cambiar el estado del flip flop.

Los LFSR son una cadena de flip-flops puestos en serie, y que las salidas de algunos de los flip-flops se las suma (X-OR) y la suma esa se pone a la entrada del flip flop de más a la izquierda. La señal que sale del flip-flop de más a la derecha es el bit que se usa para encriptar.  

La llave es el estado inicial, es decir lo que tiene cada flip flop almacenado al comienzo (esto se lo carga por ejemplo cuando se prende el equipo o cuando se inicializa/resetea el circuito). Si hay $n$ flip flops, hay $2^n-1$ llaves (porque la llave de todos ceros siempre da cero y no sirve). Y una vez puesta la llave (seed) el circuito pasa por a lo sumo $2^n-1$ estados antes de volver a repetir el estado inicial.

Vimos dos ejemplos, ambos con 3 flip flops, el primero con una sola X-OR y que pasaba por los 7 estados, y otro con 2 X-OR y que para cierto estado inicial pasaba solo por dos estados y para otro estado inicial pasaba por 4 estados (cuanto más estados, más larga es la tira de bits que sale para encriptar antes de que se vuelva a repetir).

Luego vimos que si teníamos un circuito con $n$ flip-flops, se le asigna un polinomio $P(X)$ de grado $n$ en $F_2[X]$, donde los coeficientes $p_i$ eran 1 o 0, según la salida del flip-flop $i-esimo$ se X-OReaba para el feedback. (Y viceversa, un polinomio de este estilo dice cómo construir un LFSR).

También observamos que la evolución del sistema, o sea como van saliendo los bits, se lo puede representar como una matriz $A$ multiplicada por un vector columna $v=(s_1,s_2,s_3,...,s_n)$ con los estados. Al hacer  $Av = (s_2,s_3,...,s_n,s_{n+1})$,  $A^2v =A(s_2,s_3,...,s_n,s_{n+1})=(s_3,s_4, ...,s_{n+1},s_{n=2})$. 

O sea por "arriba" sale el bit que sirve para encriptar, y por "abajo" entra el nuevo bit que genera el dispositivo.

Vimos que la matriz $A$ se la llama matriz compañera del polinomio $P(X)$ (*companion matrix*). Es una matriz que aparece en muchas instancias en matemática.

Dijimos que el polinomio característico de $A$ es $P(X)$, y el polinomio minimal también es $P(X)$. (Esto es fácil de justificar, pero no lo hicimos).

También recordamos que el polinomio característico es el que se usa para encontrar los autovalores, o sea $det(X.I_n - A)$, donde $I_n$ es la matriz identidad de $n\times n$. Recordamos que vale el teorema de Hamilton-Cayley que dice que el polinomio característico anula a la matriz. También recordamos que el polinomio minimal de una matriz A es el polinomio mónico de menor grado que anula a la matriz A. Y por algoritmo de Euclides, debe dividir al polinomio característico.

Vimos que :

a) que la matriz $A$ sea inversible es lo mismo que decir que la salida del último flip-flop del LFSR se usa para hacer X-OR para el Feedback a la entrada. 

b) que si la salida del último flip-flop NO se usa para alimentar la entrada, se lo puede quitar del circuito sin que cambie el keystream (ya que el único efecto que haría es demorar la salida en un tick más del reloj al inicializar).

La pregunta natrual es como elegir el polinomio, y el estado inicial de modo que la salida del LFSR sea lo mas larga posbile.

Lo primero que observamos es que idealmente esto no deberia depender del estado inicial, ya que de ser así, habría que tener un procedimieto preliminar que elija los estados iniciales. Por fortuna la teoria de cuerpos finitos resuelve todo esto:

1) si el polinomio es irreducible, cualquier estado inicial (salvo el cero) tiene el mismo periodo (o sea se repite despues de $k$ veces, con el mismo $k$ independiente del estado inicial).

2) Vimos (sin demostrar) que $F_q^*$, las unidades del cuerpo finito $F_q$ con $q=p^n$,  forman un grupo cíclico, de tamaño $q-1$  y por ende tiene $\varphi(q-1)$ generadores, donde $\varphi$ es la función fi de Euler. Los generadores de $(F_q)^*$ se llaman elementos primitivos. Si $a$ es un elemento primitivo de $(F_q)^*$, el único polinomio mónico irreducible en $F_p[X]$, que se anula en $a$, se llama polinomio primitivo. Los polinomios primitivos son de grado $n$, y por ende hay $\frac{\varphi(q-1)}{n}$ polinomios primitivos, o sea, un montón. Los polinomios primitivos son irreducibles, pero hay irreducibles que no son primitivos. 

Si $f$ es primitivo de grado $n$, entonces  $F_2[X]/f$ es el cuerpo finito de $2^n$ elementos. Recordar que $X$ es la raiz de $f$ en el cuerpo $F_2[X]/f$. Si $f$ es primitivo, esto dice que $X$ genera $F_2[X]/f$, o sea todos los polinomios de grado menor a $n$ son potencias de $X$. A partir de esta observación, es un paso más ver que si $A$ es la matriz compañera de $f$, entonces $ord(A)=2^n-1$. Eso significa que los polinomios primitivos dan LFSR de orden máximo.

En resumen:
3) Los LFSR que pasan por los $2^n-1$ estados son los que se construyen usando polinomios primitivos de grado $n$. 

 Es realmente una linda aplicación de cosas que vimos las clases pasadas de cuerpos finitos y polinómios. Al final del día, resulta que se pueden construír con $n$ flip flops muchos LFSR de periodo máximo $2^n-1$, y usando pocas X-OR. Además todo seed, (estado inicial) da período máximo.

Lo de LFSR se puede leer en el capítulo 6.2 del libro de Knospe, (aunque Knospe hace la matriz al revés y saca los bits por abajo, y los bits nuevos los mete por arriba) y en el capítulo 2.3 del libro de Paar.
Acá les paso a modo de ejemplo el link a un paper con una tabla de polinomios primitivos con pocos 1, o sea para diseñar circuitos con pocos flip flops. Esta tabla la hizo un ingeniero de Hewlett Packard, Gadiel Serioussi, bastante conocido.

https://shiftleft.com/mirrors/www.hpl.hp.com/techreports/98/HPL-98-135.pdf

Quizá no enfaticé lo suficiente que los LFSR apuntan a la idea que venimos discutiendo desde la clase pasada,  de construir PRNG (pseudo random number generators) para encriptar con stream ciphers, ya que a partir de una llave (seed) chica, se obtiene un keystream muy largo.

AL final de la clase mencionamos que que debido al carácter lineal del dispositivo (que en términos matemáticos dice que la salida se obtiene de hacer la matriz $A$ por el seed) los LFSR no son criptográficamente seguros, ya que si usan $m$ flips-flops, con conocer $2m$ bits consecutivos de salida se puede armar un sistema lineal de $m$ ecuaciones con $m$ incógnitas que permite encontrar la matriz $A$,  y por ende el circuito del dispositivo. Además, conocidos  $A$ y $m$ bits consecutivos de la salida, se puede predecir todo lo que saldrá del LFSR (o sea el keystream) y todo lo que salió antes invirtiendo A.

Hay un algoritmo, de Berlekam-Massey que permite resolver esto (o sea hallar $A$) más rápido que eliminación Gaussiana, que ya de por sí es rápida. 
La observación a los dos párrafos anteriores es que uno puede encontrar la matriz $A$ a partir de $2m$ bits de salida del dispositivo LFSR, o sea $2m$ bits del keystream, (que no es lo mismo que $2m$ bits consecutivos del ciphertext, ya que este último se obtiene a partir de X-OR el mensaje con el keystream). Pero eso típicamente no es problema, porque usualmente se conocen o se pueden adivinar los primeros pocos bits de un mensaje, por ejemplo por ser un encabezado, la fecha del día, etc, como ocurría con la maquina Enigma. A partir de adivinar esos primeros $2m$ bits del mensaje, se hace X-OR con el ciphertext y se tienen los $2m$ primeros bits del keystream.

### Clase 13

En la clase 13 de Criptografía del miercoles 11 de noviembre explicamos que debido al carácter lineal del dispositivo (que en términos matemáticos dice que la salida se obtiene de hacer la matriz $A$ por el seed) los LFSR no son criptograficamente seguros, ya que si usan $m$ flips-flops, con conocer $2m$ bits consecutivos de salida se puede armar un sistema lineal de $m$ ecuaciones con $m$ incógnitas que permite encontrar la matriz $A$,  y por ende el circuito del dispositivo. Además, conocidos  $A$ y $m$ bits consecutivos de la salida, se puede predecir todo lo que saldrá del LFSR (o sea el keystream) y todo lo que salió antes invirtiendo $A$.

Mencionamos que hay un algoritmo, de Berlekam-Massey que permite resolver esto (o sea hallar $A$) más rápido que eliminación Gaussiana, que ya de por sí es rápida. 

La observación a los dos párrafos anteriores es que uno puede encontrar la matriz $A$ a partir de $2m$ bits de salida del dispositivo LFSR, o sea $2m$ bits del keystream, (que no es lo mismo que $2m$ bits consecutivos del ciphertext, ya que este último se obtiene a partir de X-OR el mensaje con el keystream). Pero eso típicamente no es problema, porque usualmente se conocen o se pueden adivinar los primeros pocos bits de un mensaje, por ejemplo por ser un encabezado, la fecha del día, etc, como ocurría con la maquina Enigma. A partir de adivinar esos primeros $2m$ bits del mensaje, se hace X-OR con el ciphertext y se tienen los $2m$ primeros bits del keystream.

Luego pasamos a ver dos stream ciphers concretos optimizados para hardware: A5/1 y Trivium.

**A5/1** 

Es un stream cipher diseñado por la comunidad Europea a principios de los años 80 y puesto en uso en telefonía móvil en 1987 en las redes GSM (Global System Mobile Communications). Se usó en Estados Unidos también. Para países fuera de Europa y EEUU, lanzaron un protocolo A5/2 que era exprofeso menos seguro que el A5/1, para poder espiar más fácilmente. Ya hace mucho que el A5/2 está prohibido por lo fácil de crackear por cualquiera. 

Discutimos que originalmente los ingenieros propusieron que el sistema fuera de 128 bits de seguridad (o sea llave de 128 bits), que en ese momento (principios de los 80) creían que en 15 años seria posible crackear 128 bits, pero hoy se cree que 128 bits de seguridad es más que suficiente para asegurarse contra un ataque por fuerza bruta por muchísimos años. Sin embargo, por presiones de Inglaterra, bajaron la seguridad del A5/1 a 64 bits (para poder espiar) y aun más, la bajaron en la implementación a 54 bits, llenando 10 lugares del seed con ceros.

La implementación del A5/1 fue mantenida en secreto, hasta que en 1999 un ingeniero, con alguna información pública y desarmando un teléfono antiguo pudo hacer ingeniería inversa y descubrir completamente la implementación, que luego sí hicieron pública. Varios papers de entre 2000 y 2006 ya suponían que la NSA podía crackear el sistema, y que con cierto poder de computo se podían precalcular tablas y luego crackear el sistema en tiempo real. Los leaks de Snowden de 2013 confirmaron que NSA podía (y lo hacía!) desencriptar conversaciones en tiempo real.

Por ejemplo, se sabía de mediados del 2000 que a pesar de tener una llave de 64 bits, con $2^3=8$ mega bits de salida dejaba de pasar test estadísticos de aleatoriedad, y no servía como PRNG.
Otra cosa que discutimos es que en nuestra vida cotidiana, cambiamos el teléfono cada pocos años, entonces desde el consumidor, no sería tan problemático este tipo de cosas porque se mejora la tecnología y listo. El asunto es que hay muchas otras aplicaciones/ dispositivos que no se pueden cambiar tan alegremente y los equipos que lo soportan, como antenas satélites etc, mucho menos. Parece ser que uno de los ataques a A5/1 era que ciertos equipos (no digo celulares, sino antenas etc)  soportaban A5/2 y el mero hecho de que lo soportara, permitía descifrar A5/1, aunque la comunicación no usara A5/2: el backward compatibility puede ser muy problemático, pero típicamente inevitable.

Explicamos cómo funciona A5/1:

Son 3 LFSR específicos puestos en paralelo, uno de 19 bits, otro de 22 y otro de 23 (en circuito esto es muy económico!) la salida, o sea el keystream, se obtiene haciendo X-OR de los tres LFSR. Hasta ahí es todo lineal. El componente no lineal reside en el mecanismo de disparar los  relojes de cada LFSR (y por ende "avanzar" en la tira de bits). El mecanismo es de votación: se leen los bits de la posición 9 del  LFSR1 y de las posiciones 11 de los LFSR2 y LFSR3. La mayoría  dispara sus relojes, y si uno queda en minoría, ese no se dispara.

Por ejemplo si la lectura es 0 1 0 lo que ocurre es que LFSR1 y LFSR3 disparan su reloj (y por ende "avanzán" sus bits, mientras que el LFSR2, queda quieto). Si la lectura fuera 0 1 1 avanzan el LFSR2 y LFSR3 mientras que LFSR1 queda quieto. La lectura 0 0 0 los tres disparan su reloj.
 
 Una cuenta fácil indica que los LFSR se disparan con probabilidad 3/4 en cada votación (fíjense que esto ya da cierta asimetría). El hecho de que la votación venga de bits del "principio" también fue explotado como vulnerabilidad.

Desde el punto de vista de la ingeniería, este mecanismo es muy sencillo, económico, rápido y básicamente impredecible salvo que se disponga de mucho poder como la NSA. 

Ahí discutimos también que sería factible modificar esto para hacerlo más seguro, por ejemplo poniendo LFSR más largos, o más cantidad, por ejemplo 5 en lugar de 3. Esto seguiría siendo circuitalmente económico y rápido. 

Los problemas de hacer esto son los siguientes: puede pasar que al agregar más LFSR, se vuelva teóricamente más difícil de predecir, pero que internamente ocurra algo que por ejemplo en ciertos casos large periodos cortos, o patrones. O sea, no por creer que la cosa parezca más difícil es realmente más difícil en la práctica. Pero el problema más grave es de implementación: Al final del día, estos son circuitos eléctricos, o sea, objetos físicos y un atacante podría (y se hace) atacar/modificar al dispositivo físico en sí mismo, con microscopios, calor, laser, etc etc. Entonces si la fabricación no es en masa, una empresa (que no sea gigante tipo Apple, IBM) tendría que por sí misma comprar los componentes y ensamblar o peor aún mandar a fabricar a otra empresa (Recuerden que por ejemplo, hace poco hubo un ataque en masa de Israel a Hezbollah en el Libano donde los israelíes hicieron explotar todos los pagers en simultáneo, aparentemente, el sabotaje fue cuando una empresa taiwanesa fabrico los pagers), y estos son vulnerabilidades enormes, por más que los aspectos teóricos de funcionamiento sean perfectos.

Al final del día la dificultad no sería solo desarrollar stream ciphers más o menos seguros, sino lograr convencer a otros que sean usados.

Lo de A5/1 se puede ver en Wikipedia. Esta muy escueto en ejemplo 6.20 del libro de Knospe. Más detallado y con ataques, en el libro de Aumasson Pg 98 a 101.

También vimos **Trivium**. Es un stream cipher del 2008, surgido por una competición llamada eStream para fomentar stream ciphers. Trivium fue uno de los 3 stream ciphers seleccionados para ser implementados en hardware. Este también esta inspirado en los LFSR, pero es sustancialmente más difícil de explicar por email en texto. Está mencionado al pasar en el libro de Knospe ejemplo 3.19. Y está explicado con más detalle en el libro de Paar, páginas 61 a 64, y mencionando en el libro de Katz-Lindell pg 213.

En lineas generales Trivium son 3 circuitos (similares a) LFSR puestos en paralelo, de 93, 84 y 111 bits respectivamente, a los que se hace X-OR para sacar el key stream. En circuito Trivium usa 299 flip flops, 3 ANDs y 11-X-OR's. O sea, re contra económico. 

La idea, en lugar de usar un mecanismo de votación para disparar relojes, es usar tres compuertas AND, o sea 3 multiplicaciones para dar no linealidad, y sumarlas X-OR con otros estados para alimentar las tres entradas.

Las ecuaciones que describen el sistema son simples de escribir, están en la página 63 del libro de Paar. 

La llave es de 80 bits, y usa un IV (Initialization Value) de 80 bits. Se inicializa el circuito y se dispara el reloj $4 \times 288 = 1152$ veces antes de largar el primer bit del keystream. La idea de hacer esto es mezclar bien las cosas antes de mostrar la salida, para lograr mayor "confusión". 
Hasta hoy no hay ataques eficaces contra Trivium, ni siquiera se sabe el período de la salida. Los autores garantizan período de al menos $2^64$ bits, que es lo que pedía la competición, pero argumentan heurísticamente que con probabilidad muy alta el período debería ser como poco  $2^93-1$. (Lo más largo posible es $2^288-1$, 288 es la cantidad total de flip-flops).

Acá les mando dos papers:

El de la especificación de Trivium, y uno del 2020 que hace un ataque a Trivum, manipulando los chips para sacar la clave. Ambos son interesantes para mirar por arriba al menos. 

Luego pasamos a ver stream ciphers optimizados para software. 

**Salsa20**, y su variante **ChaCha** fueron desarrollados en 2005 y 2008 por el matemático Daniel Bernstein. Son muy rápidos en software, incluso más rápidos que el block cipher AES cuando el chip no tiene instrucciones dedicadas para el block cipher AES. 

La idea de construcción de Salsa20 es simple, y está basada en la confección de block ciphers de difusión y confusión.

Los detalles finos son difíciles de escribir por email, pero básicamente consta de una matriz $S$ de 4 por 4 con cada entrada un número de 32 bits, considerado como elemento de $Z/2^{32}Z$ a la que se le hacen las siguientes operaciones:

1) una operación que se llama QUARTER ROUND (y)  que opera en las 4 entradas de un vector  $y = [A \:B \:C \:D]$ mezclándolas haciendo:

    a) sumas establecidas por el algoritmo en $Z/2^{32}Z$ entre $A,B,C,D $

   b) shifts a izquierda cíclicos en esas sumas (o sea, lo que sale por la izquierda entra por la derecha).

      a) y b) dicen cómo pasar de un estado 
            $y = [A B C D]$
      a otro nuevo estado 
           QUARTER ROUND (y) = [A' B' C' D'] 
     cambiando en este orden B, C,D, y por último A.

      Por ejemplo la regla para cambiar B es B = B X-OR ( (A+D)<<<7 ), donde <<<7 significa hacer un shift de 7 bits.

2) una operación ROW ROUND(S), que hace cuatro quarter rounds, uno por cada fila de la matriz $S$ del siguiente modo:

    i)  a la primera fila como está, 

    ii)  a la segunda fila corrida en 1 a la izquierda, 

    iii) a la tercera fila en 2 a la izquierda 

    iv) a la cuarta fila corrida en 3 a la izquierda.
3) una operación COLUMN ROUND (S)= ROW ROUND( S^t )^t. (o sea, transpone la matriz, le hace ROW ROUND y vuelve a transponer.

4) DOBLE ROUND (S) = ROW ROUND ( COLUMN ROUND (S) )

5) Se repite 10 veces el DOBLE ROUND (S).

Esto garantiza que se mezclan bien las entradas originales de $S$.

Ahora hay que especificar como se llena la matriz $S$: la llave son 8 entradas de la matriz, cada una de 32 bits, ( o sea que la llave es de $2^32^5 = 2^8 = 256$ bits) , las 4 entradas de la diagonal son fijas, y 100% determinadas por el algoritmo, y es un pun de la frase
"expand 32-byte k" separada en 4 bloques de cuatro letras. Luego la matriz tiene 2 entradas, o sea 64 bits, de counter, y otras 2 entradas, o sea otros 64 bits, de NONCE (o IV ).

Todas las entradas de la matriz que queda después de hacer:

        ( 10 DOBLE ROUND(S) ) + S 
          
(la suma es coordenada a coordenada en $Z/2^{32}Z$ )  se usan para encriptar. O sea, se encripta de a 512 bits a la vez, haciendo como todo stream cipher una X-OR del keystream con el plaintext para obtener el ciphertext. 

Con una misma llave $k$ y un mismo NONCE N, SALSA20 da un keystream de $2^73$ bits, (que es enorme). Esto se obtiene incrementando el Counter y largando como bits del stream cipher Salsa20(k,N, 0), Salsa20(k,N,1),  Salsa20(k,N,2), ...donde k es la llave de 512 bits, N es el NONCE y 0,1,2,...es el counter.

Como cualquier aplicación práctica, no hay motivo teórico que justifica Salsa20 sea un PRNG. De hecho, se sabe que Salsa20/8, o sea Salsa20 pero solo con 4 DOUBLE ROUNDS, hay un ataque teórico que en $2^{251}$ intentos encuentra la llave, (en lugar de brute force attack que requeriría de probar con $2^{256}$ llaves). Como cualquier cosa de más de $2^{100}$ el ataque es  técnicamente inviable en la práctica.

Salsa20 está bien diseñado contra lo que se llama "differenial cryptoanalysis", que es una técnica de ataque (dentro del estilo CPA, Chosen Plaintext Attack) que mira cómo evoluciona la encriptación al cambiar unos bits en el mensaje (o sea, no compara plaintext con ciphertext sino los cambios en el ciphertext a partir de cambios en el plaintext) para detectar bias, e idealmente encontrar la llave.

ChaCha, es una variante de Salsa muy usada en aplicaciones, y es uno de los stream ciphers para software seleccionados en la competición europea e-STREAMS. El mecanismo de ChaCha20 es el mismo que el de Salsa20. 

Antes de la competición e-STREAMS, los stream ciphers eran casi mal vistos. La competición tenía la intención de revertir esa percepción y lo logró. Los stream ciphers anteriores, como A5/1 eran inseguros porque estaban diseñados para serlo, pero hoy no hay motivo teórico de fondo fuerte para preferir stream ciphers como Salsa20 o Trivium sobre block ciphers como AES. Las preferencias son más bien asociadas a la implementación, los recursos, o los standards. AES es un standard de la NIST, (e imagino que muchas cosas en Estados Unidos deben estar forzadas a usar AES), mientras que los otros son recomendaciones de e-STREAMS. 

Casi todo esto está explicado en las páginas 106 a 113 en el libro de Aumasson, además con criptoanálisis y con ejemplos numéricos de cómo cambian dos matrices iniciales $S$ luego de algunos pocos rounds, con un solo bit de diferencia en la llaves). 

En las páginas 130 a 134 en el libro de Knospe está el algoritmo de Salsa y ChaCha, sin discusión del criptoanálisis.
También está en las páginas 55 a 61 del libro de Paar, en ese libro también es relevante la sección 2.5 Further reading.


También les mando un link a un artículo que apareció en el NY Times, sobre algo de criptográfica con la CIA.

https://www.nytimes.com/2026/06/12/science/kryptos-sale-cryptography.html

sobre el mismo tema, pero el año pasado, salió un artículo el año pasado, para mí aun más interesante:

https://www.nytimes.com/2025/10/16/science/kryptos-cia-solution-sanborn-auction.html

La historia del artículo del 2025 es más o menos así: La CIA tiene una escultura a la entrada de su edificio desde 1990, es un criptograma. 3 de los 4 ciphertext ya fueron descifrados hace años. El escultor, estaba por subastar la solución del 4to criptograma, y esperaba ganar 500.000 usd. Por algo que salió en la prensa, dos personas buscaron en el Smithsonian Institution los archivos del escultor, y entre ellos estaba un papel con la solución!!!
El escultor los contactó para darles plata y que se queden callados. Los tipos dijeron que no. La casa de subasta los intimó legalmente a que no develen el criptograma porque interfiere con negocios etc etc. 

Yo encuentro esto fascinante y muy afín a cosas que hablábamos ayer en clase, porque al final del día, son todos ejemplos de lo mismo: cómo las fallas son por cosas zonzas y no por la teoría, que la teoría no es todo, y las características humanas que hacen fallar los sistemas son pocas: estupidez, ambición, falta de rigor, despecho, (una vez más me viene a la mente la máquina ENIGMA).

>**Fe de erratas**:
>
> Aprovecho la ocasión para corregir un error, del que se percató un compañero. La tabla de poliniomos que les pasé en un link, es de polinomios irreducibles, no necesariamante primitivos. Acá les paso una tabla de polinomios primitivos en $F_2$, uno por cada grado, hasta grado 100.
>Está extraida del libro de Lidl y Niederreiter "Finite Fields", que es un libro viejo (1995) pero muy usado de cuerpos finitos en electrónica y computación.
>
>Copio textual el mensaje del compañero detectando el error:
>
>Por las dudas les comento que el link compartido lleva a una tabla de polinomios irreducibles, no primitivos. En el ejercicio 2 de la guía 10, si usamos el polinomio mencionado en la tabla del ingeniero de HP ("8,4,3,1", o sea $x ^ 8 + x ^ 4 + x ^ 3 + x + 1$), si bien no es algo que pida el ejercicio, comprobé computacionalmente que con estado inicial FF = 11111111 el período es 51, y no $2 ^ 8 - 1 = 256 - 1 = 255$. Si en cambio uno prueba por ejemplo con $x ^ 8 + x ^ 4 + x ^ 3 + x ^ 2 + 1$, uno de los $\varphi(q - 1) / n = \varphi(255) / 8 = 128 / 8 = 16$ polinomios primitivos de grado 8 en $F_2[x]$ (que por cierto mañana les voy a preguntar por qué vale esta fórmula pues en clase no lo entendí del todo), el periodo ahora si es 255, el máximo posible con 8 flip-flops (osea dicho polinomio si es primitivo, a diferencia del poli del ingeniero de HP).