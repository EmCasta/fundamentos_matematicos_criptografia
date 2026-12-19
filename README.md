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
Por supuesto, es necesario tener instalados Docker y bash.
