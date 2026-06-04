# CAMPOS VECTORIALES VIVOS - CIAF 2026

## Integrantes

* Ángel Arenas Coral


---

## Descripción del Proyecto

Este proyecto implementa y verifica numéricamente tres conceptos fundamentales del cálculo vectorial:

1. Teorema de Green.
2. Campos Conservativos.
3. Teorema de Stokes.

Las soluciones analíticas son comparadas con aproximaciones numéricas utilizando herramientas computacionales de Python como NumPy y SciPy. Adicionalmente, se generan visualizaciones gráficas que permiten interpretar geométricamente los resultados obtenidos.

---

## Estructura del Proyecto

```text
TRABAJO FINAL
│
├── src
│   ├── vector_engine.py
│   └── visualizacion.py
│
├── test
│   └── test_engine.py
│
├── output
│
├── docs
│
├── requirements.txt
└── README.md
```

---

## Instalación

Instalar dependencias:

```bash
pip install -r requirements.txt
```

o manualmente:

```bash
pip install numpy scipy matplotlib pytest
```

---

## Ejecución

### Ejecutar cálculos matemáticos

```bash
python src/vector_engine.py
```

### Generar visualizaciones

```bash
python src/visualizacion.py
```

### Ejecutar pruebas unitarias

```bash
pytest test/test_engine.py -v
```

---

## Resultados Analíticos vs Numéricos

| Ejercicio    | Resultado Analítico | Resultado Numérico | Error Relativo |
| ------------ | ------------------: | -----------------: | -------------: |
| Green        |           75.398224 |          75.398224 |          ≈ 0 % |
| Conservativo |            3.000000 |           3.000000 |            0 % |
| Stokes       |           12.566371 |          12.566371 |          ≈ 0 % |

---

## Capturas de las Figuras Generadas

### Figura 1 – Teorema de Green

![alt text](image.png)

### Figura 2 – Función Potencial y Gradiente

![alt text](image-1.png)

### Figura 3 – Teorema de Stokes

![alt text](image-2.png)

---

## Conclusiones

Los resultados obtenidos muestran una concordancia prácticamente exacta entre las soluciones analíticas y las aproximaciones numéricas. Esto valida la correcta implementación de los métodos computacionales empleados y demuestra la utilidad de Python como herramienta de apoyo para el análisis de problemas de cálculo vectorial.
