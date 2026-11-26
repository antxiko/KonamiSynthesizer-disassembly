# Por dentro

## Empezar

Para reproducir este desensamblado hace falta Python 3, GNU make y
[Pasmo](https://pasmo.speccy.org/). La imagen del cartucho **no viaja en este
repositorio**: cada cual pone la suya.

```
synth.rom    32.768 bytes
sha256       a2eea29f13662acea8d0cbe2b4e95201a29e82e0c3c38dd24e910e9325a90a0d
```

Con el fichero en la raíz del repositorio:

```
make            # listado, verificación, coherencia y tests
```

### Qué hace cada paso

| orden | qué hace |
|---|---|
| `make comprueba` | comprueba el sha256 de la ROM |
| `make listado` | traza el flujo y genera `src/synth.asm` desde el binario y las notas |
| `make verify` | reensambla el listado y compara el sha256 con el de la ROM |
| `make sanity` | comprueba que ningún dato sale como código y que no queda un byte sin asignar |
| `make test` | los tests |
| `make densidad` | cuántas instrucciones llevan comentario, rutina a rutina |
| `make imagenes` | dibuja las imágenes de la web desde la ROM |
| `make coteja` | coteja esas pantallas con los volcados de openMSX |
| `make web` | genera las páginas HTML y comprueba los enlaces |

`make verify` es el que decide: tiene que acabar con `OK: reproducible byte a
byte`.

### Dónde está cada cosa

| fichero | qué es |
|---|---|
| `src/synth.notes` | los nombres, los comentarios y los bloques de datos, anclados a dirección |
| `src/synth.entries` | los puntos de entrada que el trazado no puede deducir, cada uno con su porqué |
| `src/synth.nocode` | las zonas que no son código aunque el trazado pueda entrar |
| `src/synth.asm` | el listado comentado, generado |
| `tools/z80trace.py`, `tools/mkasm.py` | el trazador y el generador del listado |
| `tools/flujos.py` | el RLE con el que el cartucho escribe la VRAM |
| `tools/motor.py` | SYN escrito de nuevo: el sintetizador, muestra a muestra |
| `tools/sonido.py` | PLAY: los timbres tocados como los toca el cartucho, en WAV |
| `tools/timbres.py` | la tabla de los dieciséis timbres de fábrica |
| `tools/pantallas.py`, `tools/imagenes.py` | montan cada pantalla desde las tablas y la pintan |
| `tools/coteja_todo.py`, `tools/coteja_dac.py` | el cotejo con los volcados de openMSX y con lo que llega al DAC |
| `tools/omsx_*.tcl`, `tools/lanza_*.sh` | las sondas de openMSX: ver [En el emulador](POR-DENTRO.html) |

Las páginas: [El programa](EL-JUEGO.html), [El cartucho](POR-DENTRO.html),
[El código](POR-DENTRO.html), [Hallazgos](CURIOSIDADES.html),
[En el emulador](POR-DENTRO.html) y [Preguntas abiertas](CURIOSIDADES.html).

## El cartucho

32 KB sin mapeador, en las páginas 1 y 2 (`0x4000`-`0xBFFF`), y el
convertidor digital-analógico: **el DAC es cualquier escritura en `0x4000`**,
8 bits sin signo con el reposo en `0x80`. El cartucho **no lleva RAM**: el
sample vive en la RAM del ordenador, en `0x8000`-`0xBFFF`, y el programa
cambia esa página entre la RAM (`0x4105`) y el cartucho (`0x410D`) con
ENASLT, según toque tocar o pintar.

### El arranque

`0x4000`: "AB" e INIT en `0x4054`. INIT apunta las ranuras de las páginas 1 y
2 (`0x40D4`) y copia a `H.STKE` un `rst 0x30` a `0x406E`: el programa
arranca cuando el BASIC termina de arrancar. Entonces borra las variables,
pone `H.KEYI` y, antes de dejar entrar interrupciones, llena el sample de
silencio.

La primera rutina de interrupción (`0x4118`) no hace más que subir el DAC de
0 a `0x80`, un paso por interrupción, 129 veces; luego cede el gancho a la
rutina de cada cuadro (`0x4015`). Así el altavoz no da el golpe del
encendido.

### El mapa de la ROM

| desde | hasta | qué |
|---|---|---|
| `0x4012` | `0x4D04` | el arranque, la intro, las pantallas, el teclado, los efectos del PSG |
| `0x4D04` | `0x55E8` | FILE: la cinta, el código de disco y la impresora |
| `0x55E8` | `0x5D3A` | SYN: el sintetizador |
| `0x5D3A` | `0x7135` | PLAY: las 39 rutinas que tocan el sample |
| `0x7200` | `0x8000` | las catorce ondas del oscilador, 256 bytes cada una |
| `0x8000` | `0xA3AA` | los gráficos de todas las pantallas, en RLE |
| `0xA3AA` | `0xA5AA` | los dieciséis timbres de fábrica, 32 bytes cada uno |
| `0xA5AA` | `0xBB6D` | TONE EDIT, WAVE EDIT, la copia, la lista y FILE |
| `0xBB6D` | `0xBEA6` | LAYOUT y la demo de la intro |
| `0xBEA6` | `0xBF62` | los efectos del PSG y sus listas |
| `0xBF62` | `0xC000` | `RC741 86 5 31`, relleno y la marca oculta de Konami |

El reparto entero, byte a byte, está en `src/synth.notes`: el código son
16.229 bytes y los datos 16.539, y no queda ninguno sin explicar.

### La RAM

| dirección | qué |
|---|---|
| `0x8000`-`0xBFFF` | el sample: 16 KB de muestras de 8 bits, silencio en `0x80` |
| `0xC000`-`0xCFFF` | las dieciséis ondas del usuario, 256 bytes cada una |
| `0xD000`-`0xD1FF` | los dieciséis timbres, 32 bytes cada uno |
| `0xD200`-`0xD22F` | el LAYOUT: la nota de cada una de las 48 teclas |
| `0xD230`-`0xD2AF` | por tecla, la rutina de PLAY y su retardo |
| `0xD800`-`0xDEFF` | las variables: la fase, las teclas, la pantalla, la copia de los sprites |
| `0xD854` / `0xD855` | las ranuras de la RAM y del cartucho en la página 2 |
| `0xDB00` | el timbre en curso |
| `0xDC00`-`0xDC18` | el timbre que SYN está sintetizando |
| `0xDC19` | el puntero de escritura de SYN |
| `0xDCFD` / `0xDCFE` | la página de bucle y la longitud del sample |
| `0xDD00`-`0xDDFF` | la onda del usuario preparada para escucharla |
| `0xDF00` | la pila, hacia abajo |

### La VRAM

SCREEN 2, con los registros de `0x4295`: colores en `0x0000`, patrones en
`0x2000`, nombres en `0x3800`, atributos de sprite en `0x3B00` y patrones de
sprite en `0x1800`. Los tiles 0 a 15 son cuadros lisos de los dieciséis
colores, la fuente va del `0x10` (las cifras) y del `0x21` (las letras), y
cada pantalla trae sus patrones, colores y nombres en RLE desde la página 2
del cartucho (`0x4358`): un byte de control menor que `0x80` repite el
siguiente, `0x80` + n copia n bytes, `0x80` trae otra dirección y 0 acaba.

### El PSG

Solo para los efectos: tres canales (`0xD810`, cinco bytes cada uno) con
listas de notas en `0xBEFE`. El cursor hace el efecto 1, una operación
acabada el 2, un cambio de pantalla el 5 y la intro el 8 (`0xBEBF`).

## El código

8.637 instrucciones en 1.187 rutinas, todas con nombre o con comentario;
3.767 instrucciones llevan comentario, el 43,6 %. El listado se genera
desde `src/synth.notes` y reensambla la ROM byte a byte.

### Cada cuadro

`H.KEYI` (`0x4015`) lleva el programa: los efectos del PSG, las teclas
(`0x4817`: la primera pulsada como fila × 8 + bit + 1, con repetición a los
40 cuadros) y la fase de la pantalla. En la intro, `0xD800` es la fase y
`0xD801` el paso, y cada fase es una cadena de `djnz`; en el programa,
`0xD8F4` es la pantalla y `0x4805` la tabla de las nueve. SYN y PLAY cierran
las interrupciones y las abren al acabar.

### SYN, el sintetizador

`0x55F0` prepara y `0x5767` da una vuelta por muestra: el LFO, las tres
envolventes, el oscilador, el filtro, la amplitud, y el byte a la RAM.

- **La duración** (`0x5613`): la mayor de las tres envolventes en muestras,
  más la relajación del amplificador, redondeada a página; si pasa de 16 KB
  no se calcula. Cada 1/128 de esa duración hay un *tic* que mueve el cursor
  de la pantalla (`0x4BD9`).
- **Las envolventes** (`0x5829`, `0x58D5`, `0x5981`) son una misma máquina de
  estados, la fase en un puntero: el ataque sube el nivel de 1 en 1 cada A
  muestras hasta 255, la caída lo baja cada D hasta S, el sostenido espera a
  que las tres estén en el suyo, y la relajación baja cada R hasta 0. Un
  parámetro a cero salta la fase.
- **El oscilador** (`0x5A4B`) lleva una fase de 16 bits que avanza FEET × 256
  por muestra, más o menos lo que digan el LFO y la envolvente del oscilador,
  y lee la onda en su byte alto.
- **El filtro** (`0x5B1C`) son dos etapas de un polo con realimentación: el
  corte es CUT más lo que manden la envolvente y el LFO del filtro, y RES
  (0-8) elige en `0x5C12` y `0x5C1B` la realimentación y la ganancia. La
  salida es la segunda etapa (BPF), la primera (LPF) o lo que queda de la
  entrada menos la primera (HPF), según el byte 24 del timbre.
- **La amplitud** (`0x5C7E`): la muestra por el LFO del amplificador y por el
  nivel de su envolvente.
- **El bucle**: cuando el oscilador y el filtro han llegado a su sostenido y
  el puntero cae en principio de página, esa página se apunta en `0xDCFD`
  (`0x59D9`); PLAY la repetirá mientras se tenga la tecla. Con EG TYP en DUR
  no hay bucle.

`tools/motor.py` es este código escrito de nuevo en Python, con su
aritmética de 8 y 16 bits y sus redondeos; `tests/test_motor.py` comprueba
que los dieciséis timbres salen byte a byte iguales que lo que el Z80 escribe
en openMSX.

### PLAY, la altura de la nota

Tres tablas de trece rutinas (`0x5E8B` con página de bucle, `0x6709` sin
ella, `0x6EBB` para escuchar en WAVE EDIT). Cada tecla tiene en `0xD230` una
rutina r y un retardo D (`0x5DA9`, y `0x5E29` por nota), y la rutina es
siempre lo mismo: el byte al DAC, D vueltas de un bucle de espera, mirar si
la tecla sigue pulsada, y un relleno de instrucciones que no hacen nada
(`nop`, `cp 0`, `neg`, `inc ix`…).

Contado instrucción a instrucción, dentro de cada rutina todos los caminos
cuestan lo mismo por muestra, y **la rutina r tarda 59 + r + 14 × D ciclos**
de catálogo del Z80: las trece rutinas son un ajuste fino de un ciclo. En un
MSX cada búsqueda de instrucción lleva un estado de espera, y lo medido en
openMSX es 67 + 16 × D en la rutina 0 ([En el emulador](POR-DENTRO.html)).
Mientras suena la cola del sample se recorre el teclado fila a fila, y otra
tecla empieza otra nota: PLAY es monofónico.

### FILE: la cinta

En cinta (`0x4D04` graba, `0x4D8C` carga), cuatro bloques con la BIOS,
cada uno tras su cabecera:

1. dieciséis veces el tipo: `0x21` TONE, `0x22` LAYOUT, `0x23` SAMP;
2. las siete letras del nombre, en el código de la fuente (`0x21` = A);
3. la longitud en dos bytes y, solo en SAMP, la página de bucle;
4. los datos: TONE a `0xC000` (4.608 bytes), LAYOUT a `0xD200` (176), SAMP a
   `0x8000` (`0x4E7A`).

Al cargar, con el nombre en blanco vale cualquier fichero del tipo; si no,
busca el que se llama así.

La ROM lleva además rutinas para disco por la BDOS del Disk BASIC
(`0xF37D`: `NOMBRE.T`, `.K` y `.S`, y un directorio de hasta 35 nombres,
`0x4F4D`), y una opción DISK en el menú que solo se pinta si hay una unidad
(`H.PHYD`, `0x438F`). No están probadas.

La cinta que venía con el cartucho trae en sus dos caras siete SAMP: PIANO, BRASS y ORCHE de 16.384 bytes, TRUMPET de 12.288, SAMISEN
de 7.792, DOG de 3.072 y CRASH de 16.384.

### La impresora

SHIFT F3 (`0x52B7`) vuelca la pantalla en puntos por `LPTOUT`, en 64
franjas de cuatro filas y 192 columnas (`0x5419`), con las secuencias de
`0x54B6`; desde WAVE EDIT imprime además la tabla de la onda, 64 muestras con
signo en ocho filas (`0x5516`). Sale del código: no se ha probado con una
impresora.

## En el emulador

Las imágenes se montan desde la ROM, no se capturan. openMSX sirve para
**cotejar** esas imágenes con la VRAM de verdad, y para **medir** lo que dice
el código del sonido.

Todo con openMSX y la máquina `Philips_VG_8020`, un emulador cada vez.

### El cotejo de las pantallas

`tools/omsx_dibujo.tcl` sigue un guion de teclas y vuelca la VRAM, la RAM de
`0xC000` en adelante y los registros del VDP cuando se le dice;
`tools/omsx_tone16.tcl` no va a tiempos: espera a que la intro esté en el
título, arranca el programa, abre TONE EDIT y vuelca una pantalla por timbre
pasando de uno a otro con INS. `tools/coteja_todo.py` monta cada pantalla con
`tools/pantallas.py` y la compara con su volcado, byte a byte en todo lo que
escribe y punto a punto en la imagen.

| pantalla | diferencias |
|---|---|
| logotipo de Konami | 0 |
| título | 0 |
| TONE EDIT, los dieciséis timbres | 0 |
| WAVE EDIT | 0 |
| SYN | 0 |
| PLAY | 0 |
| FILE MODE | 0 |

Veintitrés pantallas. En siete de los TONE EDIT el volcado pilla el cursor
en la otra fase de su parpadeo (color 12 en vez de 8, `0xA5AA`): es el único
byte distinto y se da por bueno.

### El sintetizador

`tools/omsx_sintesis.tcl` apunta cada byte que SYN escribe en `0x57B0`;
`tests/test_motor.py` compara los dieciséis timbres con lo que da
`tools/motor.py`: iguales byte a byte.

### Lo que llega al DAC

`tools/omsx_dac.tcl` apunta cada byte que el Z80 escribe en `0x4000` con su
instante: sintetiza el timbre 1, pone a la tecla Z la rutina 9 y el retardo
11 (LA3) y la tiene pulsada medio segundo. `tools/coteja_dac.py` reconstruye
lo que tiene que llegar y lo compara:

| | |
|---|---|
| bytes al DAC | 22.273: el reposo, los 16 KB enteros y 23 vueltas más de la página de bucle `0x84` |
| distintos de `motor.py` | 0 |
| periodo entre escrituras | 254,37 ciclos de media (254 y 255); `sonido.py` usa 254,4 |

`tools/omsx_ritmo.tcl` es la medida de la que salen los ciclos de las trece
rutinas que usa `sonido.py`: cada una con D = 32 y D = 64, 3.000 muestras.

### El sample en la RAM

Con un punto de parada tras la escritura de `0x57B0`: durante SYN el registro
de ranuras vale `0xF4` (la página 2 es la ranura 3, la RAM) y el byte leído
después de escribirlo es el escrito.

## Código compartido con otros cartuchos de Konami

Este desensamblado se ha comparado, instrucción por instrucción, con
todos los demás de Konami de la serie. Cuenta un bloque cuando las
mismas instrucciones, al menos seis desde una etiqueta hasta su `ret`
o su salto sin condición, están en los dos cartuchos; las direcciones
no se miran, porque cambian de un cartucho a otro. De los otros 57,
**48** tienen al menos un bloque en común con este; estos son los
que más comparten:

| Cartucho | Bloques | Instrucciones | Por ejemplo (aquí = allí) |
|---|---:|---:|---|
| [Konami’s Game Master 2](https://antxiko.github.io/GameMaster2-disassembly/es/) | 18 | 206 | `escribe_lista` (0x4337) = `th_pinta_texto` |
| [Q\*bert](https://antxiko.github.io/Qbert-disassembly/es/) | 18 | 195 | `rle_a_vram` (0x4352) = `guion_rle` |
| [Konami’s Game Master](https://antxiko.github.io/GameMaster-disassembly/es/) | 15 | 177 | `nombre_del_punto` (0x5405) = `posicion_a_vram` |
| [The Goonies](https://antxiko.github.io/Goonies-disassembly/es/) | 15 | 165 | `rle_a_vram` (0x4352) = `guion_rle` |
| [Yie Ar Kung-Fu II](https://antxiko.github.io/YieArKungFu2-disassembly/es/) | 15 | 180 | `byte_de_teclas` (0x42B7) = `lee_las_filas_7_y_8_del_teclado` |
| [Hyper Sports 3](https://antxiko.github.io/HyperSports3-disassembly/es/) | 14 | 176 | `byte_de_teclas` (0x42B7) = `teclado_del_jugador_1` |
| [The Maze of Galious](https://antxiko.github.io/MazeOfGalious-disassembly/es/) | 13 | 177 | `rle_a_vram` (0x4352) = `rle_con_destino` |
| [Konami's Ping Pong](https://antxiko.github.io/KonamisPingPong-disassembly/es/) | 13 | 159 | `byte_de_teclas` (0x42B7) = `lee_teclado_1` |
| [F-1 Spirit — The Way to Formula 1](https://antxiko.github.io/F1Spirit-disassembly/es/) | 12 | 128 | `rle_a_vram` (0x4352) = `RLE_SIGUE_PUNTERO` |
| [Nemesis / Gradius](https://antxiko.github.io/Nemesis-disassembly/es/) | 12 | 134 | `rle_a_vram` (0x4352) = `descomprime_con_destino` |

La matriz entera, los 58 cartuchos entre sí, está en
[Las rutinas](https://antxiko.github.io/MSX-disassembly-database/es/LAS-RUTINAS.html) de la base de datos de la
serie, con el método y el programa que la mide.
