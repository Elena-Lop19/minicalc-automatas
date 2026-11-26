# Autómata Finito Determinista de Mini-Calc

## 1. Definición formal

El analizador léxico utiliza un Autómata Finito Determinista
definido mediante la quíntupla:

M = (Q, Σ, δ, q0, F)

### Conjunto de estados (Q)

Q = {
    q0, qID, qP, qPR, qPRI, qPRIN, qPRINT,
    qNUM, qASSIGN, qADD, qSUB, qMUL, qDIV,
    qLPAREN, qRPAREN, qSEMI, qERROR
}

### Alfabeto (Σ)

- Letras minúsculas: a-z.
- Dígitos: 0-9.
- Operadores: = + - * /
- Delimitadores: ( ) ;

Los espacios en blanco son gestionados por el Lexer.

### Estado inicial

q0

### Estados finales (F)

F = {
    qID, qP, qPRINT, qNUM, qASSIGN,
    qADD, qSUB, qMUL, qDIV,
    qLPAREN, qRPAREN, qSEMI
}

### Función de transición

δ: Q × Σ → Q

La función de transición se implementa mediante
una tabla en el archivo afd.py.

### Estado sumidero

qERROR

Toda transición no permitida conduce al estado sumidero.

## 2. Matriz de transiciones

La matriz agrupa los símbolos que presentan
un comportamiento equivalente.

E representa el estado qERROR.

| Estado | p | r | i | n | t | Otras letras | Dígitos | = | + | - | * | / | ( | ) | ; |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q0 | qP | qID | qID | qID | qID | qID | qNUM | qASSIGN | qADD | qSUB | qMUL | qDIV | qLPAREN | qRPAREN | qSEMI |
| qID | E | E | E | E | E | E | E | E | E | E | E | E | E | E | E |
| qP | E | qPR | E | E | E | E | E | E | E | E | E | E | E | E | E |
| qPR | E | E | qPRI | E | E | E | E | E | E | E | E | E | E | E | E |
| qPRI | E | E | E | qPRIN | E | E | E | E | E | E | E | E | E | E | E |
| qPRIN | E | E | E | E | qPRINT | E | E | E | E | E | E | E | E | E | E |
| qPRINT | E | E | E | E | E | E | E | E | E | E | E | E | E | E | E |
| qNUM | E | E | E | E | E | E | qNUM | E | E | E | E | E | E | E | E |
| qASSIGN | E | E | E | E | E | E | E | E | E | E | E | E | E | E | E |
| qADD | E | E | E | E | E | E | E | E | E | E | E | E | E | E | E |
| qSUB | E | E | E | E | E | E | E | E | E | E | E | E | E | E | E |
| qMUL | E | E | E | E | E | E | E | E | E | E | E | E | E | E | E |
| qDIV | E | E | E | E | E | E | E | E | E | E | E | E | E | E | E |
| qLPAREN | E | E | E | E | E | E | E | E | E | E | E | E | E | E | E |
| qRPAREN | E | E | E | E | E | E | E | E | E | E | E | E | E | E | E |
| qSEMI | E | E | E | E | E | E | E | E | E | E | E | E | E | E | E |
| qERROR | E | E | E | E | E | E | E | E | E | E | E | E | E | E | E |

## 3. Diagrama del AFD unificado

Los círculos dobles representan estados de aceptación.
El estado qERROR representa el estado sumidero.

```mermaid
flowchart LR
    inicio(( )) --> q0((q0))

    %% Reconocimiento de identificadores
    q0 -->|a-z excepto p| qID(((qID)))

    %% Reconocimiento de la palabra reservada print
    q0 -->|p| qP(((qP)))
    qP -->|r| qPR((qPR))
    qPR -->|i| qPRI((qPRI))
    qPRI -->|n| qPRIN((qPRIN))
    qPRIN -->|t| qPRINT(((qPRINT)))

    %% Reconocimiento de números
    q0 -->|0-9| qNUM(((qNUM)))
    qNUM -->|0-9| qNUM

    %% Reconocimiento de operadores
    q0 -->|"="| qASSIGN(((qASSIGN)))
    q0 -->|"+"| qADD(((qADD)))
    q0 -->|"-"| qSUB(((qSUB)))
    q0 -->|"*"| qMUL(((qMUL)))
    q0 -->|"/"| qDIV(((qDIV)))

    %% Reconocimiento de delimitadores
    q0 -->|"("| qLPAREN(((qLPAREN)))
    q0 -->|")"| qRPAREN(((qRPAREN)))
    q0 -->|";"| qSEMI(((qSEMI)))

    %% Estado sumidero
    qERROR((qERROR))
    qERROR -->|Σ| qERROR

    %% Colores de los estados
    classDef aceptacion fill:#d5f5e3,stroke:#196f3d,color:#000
    classDef error fill:#fadbd8,stroke:#922b21,color:#000
    classDef normal fill:#d6eaf8,stroke:#21618c,color:#000

    class qID,qP,qPRINT,qNUM,qASSIGN,qADD,qSUB,qMUL,qDIV,qLPAREN,qRPAREN,qSEMI aceptacion
    class qERROR error
    class q0,qPR,qPRI,qPRIN normal
```

### Convenciones del diagrama

- Verde: estados de aceptación.
- Azul: estados de no aceptación.
- Rojo: estado sumidero.
- Toda transición no representada gráficamente conduce a qERROR.
- La matriz de transiciones contiene la definición completa del AFD.