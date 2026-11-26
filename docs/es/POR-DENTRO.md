# Por dentro

## Empezar

El repositorio trae el listado ya generado, pero lo que de verdad importa es
que se puede **rehacer entero desde el cartucho** y que el resultado vuelve a
ser la ROM byte a byte. Eso es lo que hace que las notas se puedan creer.

### Lo que hace falta

- **Python 3** (nada más: ni una dependencia)
- **pasmo**, el ensamblador de Z80, para la prueba del reensamblado
- **make**
- Para las comprobaciones contra la máquina, **openMSX**

### El cartucho

No viaja con el repositorio. Hay que ponerlo en la raíz como `soccer.rom`,
32.768 bytes exactos:

    b9536809a1784afb2e49a43d80ba9c6c8c15cd31ecbd6c284e9bf62c6927dcd4

Para comprobar que es el mismo:

    make comprueba

### Rehacerlo todo

    make

Eso encadena las cuatro cosas que importan:

| paso | qué hace |
|---|---|
| `make listado` | traza el flujo desde los puntos de entrada y escribe `src/soccer.asm` |
| `make verify` | reensambla con pasmo y compara el sha256 con el del cartucho |
| `make sanity` | lo que el reensamblado NO puede cazar (ver abajo) |
| `make test` | los 39 tests |

### Por qué `make verify` no basta

El reensamblado demuestra que los **bytes** son los mismos, no que lo que
decimos de ellos sea cierto. Un rango de gráficos leído como código sale
idéntico al reensamblar —los bytes no cambian, cambia cómo se leen— y de paso
infla la cobertura. Por eso `make sanity` corre otras tres comprobaciones:

| comprobación | qué vigila |
|---|---|
| `check_trace.py` | que las zonas del `.nocode` no se hayan trazado como código |
| `check_datos_como_codigo.py` | que ninguno de los **125 rangos de datos** declarados salga como código |
| `check_entradas.py` | que ningún punto de entrada caiga dentro de una zona de datos |
| `presupuesto.py` | que código y datos sumen los 32.768 bytes, sin huecos |

### Lo demás

    make densidad     # cuántas instrucciones llevan comentario, rutina a rutina
    make imagenes     # dibuja las cinco láminas desde la ROM
    make vram         # las coteja byte a byte contra la VRAM de openMSX
    make web          # regenera esta web

### Dónde está cada cosa

| fichero | qué es |
|---|---|
| `src/soccer.asm` | el listado, generado |
| `src/soccer.notes` | las anotaciones: nombres, comentarios y rangos de datos |
| `src/soccer.entries` | los puntos de entrada que no se deducen solos, cada uno justificado |
| `src/soccer.nocode` | los rangos que el trazador no debe pisar |
| `tools/` | el trazador, el generador de listado, el descompresor y los dibujantes |
| `tests/` | los 39 tests, que corren sin el cartucho |

Los tests no necesitan la ROM: reconstruyen los bytes de datos leyendo las
filas `defb` del propio listado, que llevan su dirección en el comentario.

## El cartucho

### La máquina

Un MSX1: Z80 a 3,58 MHz, VDP **TMS9918**, generador de sonido **AY-3-8910**,
16 KB de VRAM y 8 KB de RAM. El cartucho aporta 32 KB de ROM y no lleva ni
mapper ni RAM propia.

### Las dos páginas

Con 32 KB el cartucho ocupa **dos páginas** del mapa de memoria, de `0x4000` a
`0xBFFF`. La RAM de trabajo empieza en `0xE000`.

| tramo | qué hay |
|---|---|
| `0x4000`-`0x4010` | la cabecera "AB" y el punto de entrada |
| `0x4010`-`0x4025` | una **segunda cabecera "AB"** que este cartucho no lee |
| `0x4025`-`0x4C19` | el armazón: escenas, VDP, VRAM, sonido, rótulos |
| `0x4C19`-`0x5645` | la presentación, el menú y el intérprete de sonido |
| `0x5645`-`0x651E` | el montaje del partido, el cuadro, el reloj y el gol |
| `0x651E`-`0x6BD8` | la tanda de penaltis |
| `0x6BD8`-`0x6D18` | la escena del logotipo |
| `0x6D18`-`0x853E` | los gráficos y sus cargadores |
| `0x853E`-`0x8787` | el mapa del campo, comprimido |
| `0x8787`-`0x9408` | las fichas, la física de la pelota y la puntería |
| `0x9408`-`0xA219` | el pase, el tiro, los fondos y los saques |
| `0xA219`-`0xB4C3` | la táctica y la inteligencia |
| `0xB4C3`-`0xB9F9` | el fuera de juego y la pantalla final |
| `0xB9F9`-`0xBFF3` | las tablas de trayectoria y de sprites |
| `0xBFF3`-`0xC000` | la marca oculta de Konami |

### La cabecera

Los cuatro primeros bytes dicen todo lo que la BIOS necesita:

    41 42 70 40    "AB", y el INIT en 0x4070

Las otras tres entradas —STATEMENT, DEVICE y TEXT— están a cero, y los seis
bytes reservados también. Es un cartucho de un solo punto de entrada.

`0x4070` engancha la interrupción en H.KEYI y se queda en el `jr $` de
`0x40BE`. **Todo el juego cuelga de la interrupción**: el bucle principal no
existe.

### La segunda cabecera, la que este cartucho no lee

En `0x4010` hay otro "AB", con el `0x07` del RC-7xx y el `0x32` del RC-732
dentro. No la lee nadie desde aquí. Es la cabecera del **Konami Game Master**,
el cartucho de trucos que se conecta en la otra ranura y busca ahí las
direcciones que puede tocar. Sólo cuatro de los cartuchos de Konami la llevan.

### La VRAM, del revés de lo acostumbrado

Los ocho registros del VDP salen de la tabla de `0x4889`, y son

    02 E2 0E 7F 07 76 03 E4

| registro | valor | qué deja |
|---|---|---|
| R0 | 0x02 | SCREEN 2 |
| R1 | 0xE2 | 16K, pantalla encendida, interrupción, **sprites de 16x16** |
| R2 | 0x0E | tabla de NOMBRES en `0x3800` |
| R3 | 0x7F | tabla de COLOR en **`0x0000`** |
| R4 | 0x07 | tabla de PATRONES en **`0x2000`** |
| R5 | 0x76 | ATRIBUTOS de sprite en `0x3B00` |
| R6 | 0x03 | PATRONES de sprite en `0x1800` |
| R7 | 0xE4 | borde y fondo |

R3 y R4 no son direcciones: son **base y máscara**. Aquí dejan el COLOR abajo
y los PATRONES arriba, justo al revés del reparto habitual. De ahí sale una
regla que vale para las diez tandas de gráficos: **el color de un volcado de
patrón está `0x2000` bytes más abajo, en la misma dirección**. Los patrones de
`0x2828` tienen su color en `0x0828`, los de `0x2998` en `0x0998`, y así con
todos.

R7 cambia con la escena: `0xE4` al arrancar y `0x00` durante el partido, o sea
que el fondo del campo es **negro**, no azul.

### El sonido

Un intérprete propio en `0x4E50`, con **54 secuencias** apuntadas por la tabla
de `0x50DA`. Los tonos salen de doce bytes en `0x50CE`, uno por semitono, y la
octava se consigue desplazando a la izquierda.

### La marca oculta de Konami

Los trece últimos bytes del cartucho, de `0xBFF3` a `0xBFFF`:

    ... 0A 32 AA

Diez bytes con el título en katakana —コナミのサッカー— escrito del revés, su
longitud (`0x0A`), el **`0x32` del RC-732** y el `0xAA` de cierre.

Que esa marca existía y qué forma tiene lo descubrió **Manuel Pazos**, y de él
sale esto: aquí sólo se ha comprobado que este cartucho la lleva y que el
número que trae dentro es el suyo.

## El código

### Todo cuelga de la interrupción

`0x4070` engancha `H.KEYI` y se queda parado en un `jr $`. A partir de ahí, el
programa entero es lo que corre cada cincuentavo de segundo. `0x40C8` reparte
la escena que diga `(0xE000)` con la tabla de nueve entradas de `0x40E3`, y
`(0xE001)` reparte el paso dentro de ella con una cadena de `djnz`.

| variable | qué es |
|---|---|
| `(0xE000)` | la escena |
| `(0xE001)` | el paso dentro de la escena |
| `(0xE003)` | el contador de cuadros, que hace de azar |
| `(0xE004)` | la cuenta de espera |
| `(0xE005)` | el cerrojo de reentrada |

### El repartidor de tablas pegadas

Casi todo el programa es una máquina de estados, y el mecanismo se repite
trece veces: un `call 0x4066` con la tabla de punteros **pegada justo detrás
del `call`**. La rutina saca la dirección de retorno de la pila, la usa como
base de la tabla, indexa con A y salta.

Cuántas entradas tiene cada tabla no está escrito en ninguna parte. Lo fija un
encaje: **ninguna entrada puede apuntar dentro de su propia tabla**, así que la
primera marca dónde acaba. Ese encaje corrigió dos que parecían de 24 y 29
entradas y son de 9 y 4.

### El del `push bc / ret`

Hay un catorceavo repartidor que no se parece a los demás. `0xB2CC` saca el
destino de la tabla de `0xB2DC`, lo apila y hace `push bc / ret`: un
`jp (bc)`, que el Z80 no tiene, escrito a mano. Para un trazador eso es el
final de una rutina, y detrás quedaban **283 bytes** que nadie alcanzaba.

### El descompresor

Casi todos los gráficos van comprimidos, con un formato de un mandato por byte
que escribe directo a la VRAM. Lo hace `L_47B7`:

| mandato | qué hace |
|---|---|
| `0x00` | cierra el bloque; es lo **único** que marca dónde acaba |
| `0x01`-`0x7F` | el byte que sigue, repetido esa cuenta |
| `0x80` | los dos bytes que siguen son una dirección de VRAM nueva |
| `0x81`-`0xFF` | copia tal cual los (mandato `& 0x7F`) bytes que siguen |

Como el tamaño no está escrito en ninguna parte, **ejecutar el descompresor es
la única forma honesta de saber dónde acaba cada bloque**. Es lo que hace
`tools/rle.py`, y es de donde salen los límites de los 125 rangos de datos
declarados.

Encima de ese formato hay dos añadidos, y los dos ahorran ROM:

- **El espejo.** `L_4836` lee cada byte y, si el bit 0 de C está puesto,
  `L_483B` lo saca con los ocho bits del revés, que en SCREEN 2 es reflejar el
  patrón. Hay dos puertas, `L_47DE` con C=0 y `L_47E2` con C=1, y las dos caen
  en el mismo bucle. El mismo bloque comprimido sirve para las dos mitades de
  un dibujo simétrico.
- **El recoloreado.** `L_4707` es el mismo bucle pasando cada byte por
  `0x4846`, que cambia los dos nibbles del byte de color por una paleta de
  cinco entradas en RAM. El mismo bloque pinta las dos camisetas.

Las puertas de volcado, todas en el mismo tramo:

| dirección | qué hace |
|---|---|
| `0x4680` | LDIRVM, un bloque sin comprimir |
| `0x4684` | FILVRM |
| `0x4687` | FILVRM en los tres tercios |
| `0x4698` | descomprime en los tres tercios |
| `0x46A8` | igual, con espejo |
| `0x46B8` | igual, cambiando el color |
| `0x47AF` | el destino va en los dos primeros bytes del bloque |

### El cuadro del partido

`0x5805` es lo que corre en cada interrupción mientras se juega, y **el orden
importa**: cada rutina cuenta con lo que dejó la anterior.

    el árbitro y las reglas          0x5818
    las tres subescenas de la falta  0x581B
    la cuenta atrás del saque        0x5828
    en qué zona está la pelota       0x582B
    cambiar de jugador con el botón  0x582E
    quién ocupa cada puesto          0x5831
    la máquina elige compañero       0x5834
    el destacado de cada mando       0x5837
    el aviso del cambio de jugador   0x583A
    el subestado del choque          0x583D
    un cuadro de la táctica          0x5840
    la lógica de los dos porteros    0x5843
    todos miran a la pelota          0x5846

Y el dibujo, después:

    guarda el fondo del bando        0x5882
    estampa el bando en el mapa      0x5885
    pone el otro bando en sprites    0x5888
    vuelca el campo a la VRAM        0x588F
    devuelve el fondo al mapa        0x5892

### Las variables del partido

| variable | qué es |
|---|---|
| `(0xE100)` | las doce fichas, 32 bytes cada una |
| `(0xE280)` | el subestado del partido |
| `(0xE281)` | el subestado de la pelota |
| `(0xE2A1)` `(0xE2A5)` | la altura y el ancho de la pelota |
| `(0xE2AB)` | su velocidad vertical |
| `(0xE2C1)` | por dónde va la ventana del campo |
| `(0xE410)` | la lista de puestos de las doce fichas |
| `(0xE527)` | el bando que lleva la cámara |
| `(0xE528)` | quién lleva la pelota |
| `(0xE52C)` `(0xE52D)` | el destacado de cada mando |
| `(0xE533)` | qué tipo de saque hay en marcha, de 1 a 10 |
| `(0xE600)` | el mapa del campo, 80 por 23 |

Dentro de una ficha, los desplazamientos que más se usan:

| +N | qué es |
|---|---|
| +0x03 | el rumbo, de 1 a 8 |
| +0x04 | la altura |
| +0x06 +0x07 | el ancho, en 16 bits |
| +0x0A +0x0B | la posición en pantalla; `0xE0` en la altura es "no se ve" |
| +0x0C | el grupo de dibujo |
| +0x0D | el dibujo dentro del grupo; el 4 es por el suelo |
| +0x15 | el número de ficha, de 0 a 11 |
| +0x16..+0x18 | a dónde tiene que ir |
| +0x1A | los cuadros que le faltan para reaccionar |

### Los ocho rumbos

Se usan a cada paso, y siempre igual:

    6  7  8
    5  ·  1
    4  3  2

El primer bando —las fichas 0 a 5— **ataca a la izquierda** y el segundo —las
6 a 11— **a la derecha**. Se comprueba por tres caminos: por dónde tiene que
estar el que recibe un pase para que sea fuera de juego, hacia dónde mira el
que saca una falta, y hacia dónde camina mientras se coloca.

## En el emulador

El emulador aquí no sirve para hacer capturas: **sirve para comprobar que lo
que decimos es verdad**. Las imágenes de esta web las dibuja Python
ejecutando los pasos del cartucho, y el emulador es quien dice si esos pasos
están bien leídos.

### Arrancarlo

    openmsx -machine Philips_VG_8020 -cart soccer.rom

Es un cartucho de 32 KB con cabecera "AB" y un solo punto de entrada, así que
arranca en cualquier MSX1 con 8 KB de RAM.

### Volcar la VRAM

    make vram

Eso hace tres cosas:

1. lanza openMSX con `tools/omsx_vram.tcl`, que **no pone ni un punto de
   ruptura**: los volcados van por reloj emulado, que es lo único que no ahoga
   al emulador;
2. en siete instantes vuelca los 16 KB de VRAM, los ocho registros del VDP, los
   4 KB de RAM de trabajo y una captura;
3. compara los volcados contra lo que monta `tools/graficos.py`, byte a byte,
   con `tools/coteja_vram.py`.

El guion tiene un perro guardián de 240 segundos de tiempo **real**: un guion
roto no puede dejar el emulador colgado.

### Lo que dice el cotejo

    titulo   COLOR 0    PATRONES 0    NOMBRES 0
    campo    COLOR 0    PATRONES 0    SPR PATR 0
             MAPA de 0xE600, 80x23:  2 de 1840
             VENTANA de 23x32:      44 de 736, y 42 son parches de jugador

La pantalla de título sale **idéntica en las tres tablas**. En el campo, las
tres tablas de gráficos también, y las diferencias que quedan están
explicadas:

- las **dos** casillas del mapa son los dos porteros, que no vienen en el
  bloque comprimido: se estampan al arrancar la jugada;
- de las 44 de la ventana, 42 son los parches de 3x3 de los jugadores que
  había en pantalla en ese momento, y las otras dos son esos mismos porteros.

El cotejo deja fuera a propósito la tabla de atributos de sprite —cambia cada
cuadro— y los tiles `0x5C` a `0x63`, que el partido reescribe en marcha para
estampar los parches. Que el mapa del campo no use ninguno de ellos —sus
casillas van del `0x01` al `0x58`— es lo que permite dibujar el campo entero
sin jugar la partida, y hay un test que lo vigila.

### Los ocho registros, comprobados

La tabla de `0x4889` dice `02 E2 0E 7F 07 76 03 E4`, y el emulador devuelve
exactamente eso en la pantalla de arranque. Durante el partido sólo cambia R7,
que pasa a `0x00`: el fondo del campo es negro.

### Mirar la RAM

El volcado incluye los 4 KB de `0xE000` a `0xEFFF`, y ahí se puede leer el
estado entero del partido: las dos paletas de camiseta en `0xE051` y `0xE056`,
las doce fichas desde `0xE100`, el mapa del campo en `0xE600`, y los cuatro
pasos por cuadro en `0xE06A`-`0xE071`. Con el nivel 1 salen `0x0100` y `0x0150`
para el bando del humano y `0x00E0` y `0x0130` para el de la máquina, que es
lo que dice la tabla de `0x57EF`.

### Un aviso

`tools/omsx_vram.tcl` cruza el menú pulsando la barra espaciadora en unos
tiempos fijos. Si Konami cambiara de idea, o si se usa otra máquina más lenta,
los volcados pueden caer en otra escena: cada `info_NN.txt` lleva la escena y
el subestado apuntados, así que se ve enseguida.

## Código compartido con otros cartuchos de Konami

Este desensamblado se ha comparado, instrucción por instrucción, con
todos los demás de Konami de la serie. Cuenta un bloque cuando las
mismas instrucciones, al menos seis desde una etiqueta hasta su `ret`
o su salto sin condición, están en los dos cartuchos; las direcciones
no se miran, porque cambian de un cartucho a otro. De los otros 57,
**52** tienen al menos un bloque en común con este; estos son los
que más comparten:

| Cartucho | Bloques | Instrucciones | Por ejemplo (aquí = allí) |
|---|---:|---:|---|
| [Knightmare](https://antxiko.github.io/Knightmare-disassembly/es/) | 26 | 305 | `lee_el_mando_1` (0x48B9) = `lee_mando_y_teclado` |
| [Yie Ar Kung-Fu II](https://antxiko.github.io/YieArKungFu2-disassembly/es/) | 25 | 276 | `latido` (0x402E) = `cada_cuadro` |
| [The Goonies](https://antxiko.github.io/Goonies-disassembly/es/) | 24 | 301 | `lee_el_mando_1` (0x48B9) = `lee_mando_y_teclado` |
| [Hyper Sports 3](https://antxiko.github.io/HyperSports3-disassembly/es/) | 23 | 232 | `escribe_un_rotulo` (0x46CE) = `pinta_guion_de_tiles` |
| [Nemesis / Gradius](https://antxiko.github.io/Nemesis-disassembly/es/) | 22 | 209 | `escribe_un_rotulo` (0x46CE) = `escribe_caracteres` |
| [Road Fighter](https://antxiko.github.io/RoadFighter-disassembly/es/) | 22 | 272 | `lee_el_mando_1` (0x48B9) = `lee_el_mando` |
| [Hyper Rally](https://antxiko.github.io/HyperRally-disassembly/es/) | 20 | 262 | `lee_el_mando_1` (0x48B9) = `LEE_MANDOS` |
| [Konami's Ping Pong](https://antxiko.github.io/KonamisPingPong-disassembly/es/) | 20 | 221 | `escribe_un_rotulo` (0x46CE) = `pinta_rotulo` |
| [King's Valley](https://antxiko.github.io/KingsValley-disassembly/es/) | 17 | 212 | `escribe_el_periodo_y_el_volumen` (0x4FDE) = `tono_con_periodo_explicito` |
| [Pippols](https://antxiko.github.io/Pippols-disassembly/es/) | 16 | 176 | `escribe_el_periodo_y_el_volumen` (0x4FDE) = `PISTA_NOTA` |

La matriz entera, los 58 cartuchos entre sí, está en
[Las rutinas](https://antxiko.github.io/MSX-disassembly-database/es/LAS-RUTINAS.html) de la base de datos de la
serie, con el método y el programa que la mide.
