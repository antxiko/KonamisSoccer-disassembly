# Lo que el cartucho dibuja

Debajo de cada imagen esta de donde sale y que se esta viendo.

![El campo entero: 80 columnas por 23 filas, 640 por 184 pixeles. No es una captura ni un montaje de capturas: es el mapa que 0x8538 descomprime en 0xE600, dibujado casilla a casilla con los patrones y los colores que dejan las diez tandas de graficos de 0x4279. La pantalla solo asoma 32 de esas 80 columnas.](../imagenes/campo.png)

*El campo entero: 80 columnas por 23 filas, 640 por 184 pixeles. No es una captura ni un montaje de capturas: es el mapa que 0x8538 descomprime en 0xE600, dibujado casilla a casilla con los patrones y los colores que dejan las diez tandas de graficos de 0x4279. La pantalla solo asoma 32 de esas 80 columnas.*

![Las 51 poses de los jugadores, sacadas del arbol de parches: 26 de un bando y 25 del otro, cada una nueve casillas de 8x8. Son los mismos dibujos con dos tablas de color distintas. El cesped de detras es el tile 0x01, el mismo con el que el mapa llena el campo.](../imagenes/fichas.png)

*Las 51 poses de los jugadores, sacadas del arbol de parches: 26 de un bando y 25 del otro, cada una nueve casillas de 8x8. Son los mismos dibujos con dos tablas de color distintas. El cesped de detras es el tile 0x01, el mismo con el que el mapa llena el campo.*

![La pantalla de titulo con su menu, montada paso a paso como la monta el cartucho. El rotulo grande no es una imagen guardada: son cinco filas de catorce patrones CONSECUTIVOS que 0x4CD3 estampa desde el 0x40. Cotejada contra la VRAM del emulador: cero bytes distintos en las tres tablas.](../imagenes/titulo.png)

*La pantalla de titulo con su menu, montada paso a paso como la monta el cartucho. El rotulo grande no es una imagen guardada: son cinco filas de catorce patrones CONSECUTIVOS que 0x4CD3 estampa desde el 0x40. Cotejada contra la VRAM del emulador: cero bytes distintos en las tres tablas.*

![La misma pantalla, montada desde la OTRA compilacion: Konami's Football, el mismo cartucho RC-732 con otro nombre. De sus 9.755 instrucciones solo una es distinta a las de Soccer, y es justo la que dice cuantas filas de tiles mide este rotulo: cinco en Soccer, cuatro aqui. Cotejada contra la VRAM del emulador: cero bytes distintos en las tres tablas.](../imagenes/titulo_football.png)

*La misma pantalla, montada desde la OTRA compilacion: Konami's Football, el mismo cartucho RC-732 con otro nombre. De sus 9.755 instrucciones solo una es distinta a las de Soccer, y es justo la que dice cuantas filas de tiles mide este rotulo: cinco en Soccer, cuatro aqui. Cotejada contra la VRAM del emulador: cero bytes distintos en las tres tablas.*

![Los 44 tiles de la fuente, del 0x10 al 0x3B, puestos en fila para poder mirarlos. El reparto explica los rotulos: las diez cifras arrancan en el 0x10, el 0x20 es el guion que separa los dos goles del marcador, las letras van del 0x21 al 0x3A y el 0x3B es el rombo con el que se dibuja a mano el marco de la pantalla final.](../imagenes/fuente.png)

*Los 44 tiles de la fuente, del 0x10 al 0x3B, puestos en fila para poder mirarlos. El reparto explica los rotulos: las diez cifras arrancan en el 0x10, el 0x20 es el guion que separa los dos goles del marcador, las letras van del 0x21 al 0x3A y el 0x3B es el rombo con el que se dibuja a mano el marco de la pantalla final.*
