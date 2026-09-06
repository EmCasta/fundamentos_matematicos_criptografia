# Fundamentos Matemáticos de la Criptografía - 2C 2026
## Dictada por Román Sasyk, FIUBA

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
1) que perfect secrecy es lo mismo que perfect indistinguishability,
 2) Que el one time pad es perfectly secret (en menses de longitud fija!)
 3) Que el tamaño del espacio de llaves debe ser igual o mayor que el espacio de mensajes para lograr perfect indistinguishability.

Mencionamos por arriba la paradoja del cumpleaños, (veremos en detalle más adelante cuando estudiemos funciones de hash, pero a los efectos de la clase, lo que dijimos es que NO es lo mismo reusar una llave (a sabiendas), que circunstancialmente, azarosamente nos toque la misma llave nuevamente.
Si lo pensábamos como que para elegir una llave metíamos todas las llaves en una bolsa y luego sin mirar sacábamos una llave, luego de usarla, debería volver a ponerse en la bolsa, en caso contrario, se filtra información, (por ejemplo, según el esquema, que tal llave, o tal ciphertex ya no puede volver a salir).

Mencionamos que los teoremas de Shannon no tienen en cuenta la capacidad computacional del adversario. Que desde 1980, las definiciones de seguridad tienen en cuenta el poder de computo del adversario y el tiempo disponible para realizar el ataque. Volveremos informalmente varias veces sobre este punto, pero ya pueden leer una primera aproximación del capitulo 2.3 de Knospe. Con más detalle y variantes prácticas está en capítulo 3 del libro de Aumasson.

Luego mencionamos modelos de ataque. De caja ciega (black box models)
a) COA 
b) KPA
3) CPA
d) CCA

En la clase 3 del miércoles 2/09, suspendida por el paro, hubiéramos mencionado los modelos de caja gris, que son los que operan con el esquema al nivel de dispositivo, como por ejemplo alterar el chip, escuchar el ruido del microprocesador, etc. (esto se puede leer en el capítulo 1 del libro de Aumasson)
Además, hubiéramos detallado un poco más los modelos de ataque, como juegos y desafíos, eso está en los capítulos 2.3, 2.4, 2.5, 2.6, 2.7 del libro de Knospe.


En general, Los temas de la clase 2 y 3  se pueden leer del libro de Knospe, capítulos 2.1 a 2.7, del capítulos 1 y 3 del libro de Aumasson, y de los capítulos 1 y 2 del libro de Katz y Lindell. Los tres libros son complementarios, así que no es que leerán las mismas cosas dichas de maneras diferentes.
Recomiendo fuertemente a quienes estén interesados profundamente en temas de criptografía, que lean estas referencias.

El estilo/temática de las clases 2 y 3,(que  mencioné que serían diferentes al estilo general de lo que sigue en el curso), es el estilo del libro de Katz-Lindell, que es también el estilo de los cursos de criptografía teórica, como el del MIT o Stanford que les pasé en las referencias. Nosotros, en nuestro curso, seguiremos más bien el enfoque un poco menos profundo (en ese aspecto) de los libros de Knospe y Paar, y el enfoque más informal pero cercano a la realidad del libro de Aumasson. 

