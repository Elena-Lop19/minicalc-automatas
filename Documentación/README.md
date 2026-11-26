# Mini-Calc – Compilador Minimalista

## 1. Información académica

- **Universidad:** Universidad de la Integración de las Américas (UNIDA).
- **Facultad:** Ingeniería.
- **Carrera:** Ingeniería en Informática.
- **Asignatura:** Teoría de Autómatas.
- **Docente:** Sebastián Fernández.
- **Año:** 2026.

## 2. Descripción del proyecto

Mini-Calc es un compilador minimalista desarrollado en Python
para el reconocimiento de instrucciones de asignación,
expresiones aritméticas e instrucciones de impresión.

El proyecto implementa dos etapas fundamentales de un compilador:

- Analizador léxico (Lexer).
- Analizador sintáctico (Parser).

## 3. Objetivo

Diseñar e implementar un analizador léxico y un analizador
sintáctico aplicando los conceptos de autómatas finitos
deterministas (AFD), expresiones regulares y gramáticas
libres de contexto (GLC).

## 4. Características de Mini-Calc

| Elemento | Descripción |
|---|---|
| Identificadores | Una letra minúscula de a a z |
| Números | Secuencias de dígitos del 0 al 9 |
| Palabra reservada | print |
| Asignación | = |
| Operadores aritméticos | +, -, *, / |
| Delimitadores | (, ), ; |
| Archivos de entrada | Extensión .calc |

El analizador sintáctico utiliza descenso recursivo y
respeta la precedencia de los operadores aritméticos.

Cada instrucción debe finalizar con punto y coma.

El alcance actual comprende el análisis léxico y sintáctico,
sin ejecución de las operaciones aritméticas.

- AFD unificado de 17 estados.
- Función de transición explícita mediante una tabla.
- Reconocimiento de tokens mediante estados de aceptación.
- Estado sumidero para transiciones no permitidas.
- Pruebas unitarias del AFD.
- Documentación formal con matriz y diagrama de transiciones.

## 5. Requisitos del sistema

- Python 3.8 o superior.
- Git para clonar el repositorio.
- Visual Studio Code (opcional).

El proyecto no requiere bibliotecas externas ni
generadores automáticos de analizadores.

## 6. Instalación

### 6.1. Verificar Python

```bash
python --version
```

### 6.2. Clonar el repositorio

```bash
git clone https://github.com/Elena-Lop19/minicalc-automatas.git
cd minicalc-automatas
```

No es necesario instalar dependencias adicionales.

## 7. Estructura del proyecto

```text
minicalc-automatas/
├── Documentación/
│   ├── README.md
│   └── AFD.md
├── pruebas/
│   ├── ejemplo.calc
│   ├── prueba_elena.calc
│   ├── prueba_error.calc
│   ├── error_parentesis.calc
│   ├── error_punto_coma.calc
│   ├── error_identificador.calc
│   ├── error_mayuscula.calc
│   ├── parentesis_anidados.calc
│   ├── test_minicalc.py
│   ├── test_afd.py
│   ├── test_tiago.calc
│   ├── test_german.calc
│   └── prueba_Mauricio_Villalba.calc
├── afd.py
├── mini_calc.py
└── INSTRUCCIONES.txt
```

## 8. Ejecución

Desde la carpeta raíz del proyecto, ejecutar:

```bash
python mini_calc.py pruebas/ejemplo.calc
python mini_calc.py pruebas/prueba_elena.calc
python mini_calc.py pruebas/test_tiago.calc
python mini_calc.py pruebas/prueba_Mauricio_Villalba.calc
python mini_calc.py pruebas/test_german.calc
python mini_calc.py pruebas/parentesis_anidados.calc
python mini_calc.py pruebas/prueba_error.calc
python mini_calc.py pruebas/error_parentesis.calc
python mini_calc.py pruebas/error_punto_coma.calc
python mini_calc.py pruebas/error_identificador.calc
python mini_calc.py pruebas/error_mayuscula.calc
```

El programa mostrará los tokens reconocidos, indicando:

- Tipo de token.
- Lexema.
- Número de línea.
- Número de columna.

Posteriormente realizará el análisis sintáctico.

Si el archivo es válido, mostrará:

```text
El análisis sintáctico finalizó exitosamente sin errores.
```

## 9. Casos de prueba

### 9.1. Programa válido

Archivo: `ejemplo.calc`

```text
x = 10 + 5 * 2;
y = (x - 4) / 2;
print y;
```

Ejecutar:

```bash
python mini_calc.py pruebas/ejemplo.calc
```

Resultado esperado: análisis léxico y sintáctico exitosos.

### 9.2. Error léxico

Archivo: `prueba_error.calc`

```text
x = 5 + @;
```

Ejecutar:

```bash
python mini_calc.py pruebas/prueba_error.calc
```

Resultado esperado: detección del carácter inválido.

### 9.3. Error sintáctico

Archivo: `error_parentesis.calc`

```text
x = (5 + 2;
```

Ejecutar:

```bash
python mini_calc.py pruebas/error_parentesis.calc
```

Resultado esperado: error sintáctico por falta del
paréntesis de cierre.

### 9.4. Pruebas adicionales propuestas

| Entrada | Resultado esperado |
|---|---|
| `x = 8 + 2;` | Válido |
| `print (x * 3);` | Válido |
| `ab = 3;` | Error léxico |
| `x = 5 + @;` | Error léxico |
| `x = (5 + 2;` | Error sintáctico |
| `x = 5 + 2` | Error sintáctico |
| `aB = 5;` | Error léxico en línea 1, columna 2 |
| `x = (10 + (5 * 2)) / 2;` | Válido |
| `printa x;` | Error léxico |
| `p = 5;` | Válido |

### 9.5. Pruebas automatizadas

El proyecto utiliza unittest, perteneciente a la
biblioteca estándar de Python.

**Pruebas de integración del Lexer y Parser:**

```bash
python pruebas/test_minicalc.py
```

Resultado esperado: 12 pruebas exitosas.

**Pruebas unitarias del AFD:**

```bash
python pruebas/test_afd.py
```

Resultado esperado: 9 pruebas exitosas.

**Ejecución de todas las pruebas:**

```bash
python -m unittest discover -s pruebas -v
```

Resultado esperado: 21 pruebas exitosas (OK).

Las pruebas verifican:

- Reconocimiento de programas válidos.
- Detección de errores léxicos y sintácticos.
- Posición exacta del EOF y caracteres inválidos.
- Reconocimiento de identificadores y palabras reservadas.
- Reconocimiento de números, operadores y delimitadores.
- Estados de aceptación.
- Comportamiento del estado sumidero.
- Función de transición total del AFD.

### 9.6. Prueba aportada por Tiago

```bash
python mini_calc.py pruebas/test_tiago.calc
```

### 9.7. Prueba aportada por Mauricio

```bash
python mini_calc.py pruebas/prueba_Mauricio_Villalba.calc
```

Resultado esperado: análisis léxico y sintáctico sin errores.

### 9.8. Prueba aportada por Germán

```bash
python mini_calc.py pruebas/test_german.calc
```

Resultado esperado: análisis léxico y sintáctico sin errores.

## 10. Documentación técnica

La documentación del proyecto contempla:

- Modelado del autómata finito determinista.
- Tabla de transiciones.
- Expresiones regulares.
- Gramática libre de contexto.
- Eliminación de recursividad izquierda.
- Árboles de derivación.
- Implementación del Lexer y Parser.
- Manejo de errores y casos de prueba.
- [Autómata Finito Determinista](AFD.md):
  definición formal, conjunto de estados, alfabeto,
  matriz de transiciones y diagrama del AFD unificado.

El informe técnico y el video demostrativo se encuentran
pendientes de incorporación al repositorio.

## 11. Integrantes

- María Elena Lopez Ozorio.
- Mauricio Francisco Villalba Ocampo.
- Tiago Benjamín Solís Leguizamón.
- Catalina Ullon Colina.
- Germán Matías Alejandro Cardozo Baldovino.
- Sonia Medina.

## 12. Referencias bibliográficas

- Aho, Lam, Sethi y Ullman (2008). Compiladores:
  Principios, técnicas y herramientas.
- Cooper y Torczon (2011). Engineering a Compiler.
- Hopcroft, Motwani y Ullman (2007). Introducción a la
  teoría de autómatas, lenguajes y computación.
- Wirth (1996). Compiler Construction.