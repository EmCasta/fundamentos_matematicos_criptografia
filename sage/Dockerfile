# Usamos Ubuntu 22.04 para poder instalar SageMath directamente desde apt
FROM ubuntu:22.04

# Evita que el instalador interactivo se detenga pidiendo zona horaria
ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    sagemath \
    sagemath-jupyter \
    python3-pip \
    python3-dev \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Definimos el directorio de trabajo dentro del contenedor
WORKDIR /cripto

EXPOSE 8888

# Por defecto, al iniciar el contenedor se abrirá la consola interactiva de Sage
CMD ["bash"]

