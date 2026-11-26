#!/usr/bin/env python3
"""El CONTENIDO de la portada: los hallazgos y los pies de la galeria.

Va aparte de make_web.py a proposito. make_web.py es el generador -la
plantilla, la maquetacion, el HTML- y no cambia de un juego al siguiente; esto
es lo unico que hay que reescribir entero en cada cartucho. Teniendolo separado
no hay que ir buscando los textos del juego anterior dentro del generador, que
es justo como se han colado los nombres equivocados otras veces.

Cada hallazgo es (titulo, html) y cada entrada de galeria
(fichero, pie en castellano, pie en ingles).

Todas las cifras de aqui estan medidas sobre este cartucho, con las
herramientas de tools/, y no copiadas de ningun otro proyecto.
"""


GALERIA = [
    ("campo.png",
     "El campo entero: 80 columnas por 23 filas, 640 por 184 pixeles. No es "
     "una captura ni un montaje de capturas: es el mapa que 0x8538 "
     "descomprime en 0xE600, dibujado casilla a casilla con los patrones y "
     "los colores que dejan las diez tandas de graficos de 0x4279. La "
     "pantalla solo asoma 32 de esas 80 columnas.",
     "The whole pitch: 80 columns by 23 rows, 640 by 184 pixels. Not a "
     "capture nor a montage of captures: it is the map 0x8538 decompresses "
     "into 0xE600, drawn tile by tile with the patterns and colours the ten "
     "graphics batches at 0x4279 leave behind. The screen only ever shows 32 "
     "of those 80 columns."),

    ("fichas.png",
     "Las 51 poses de los jugadores, sacadas del arbol de parches: 26 de un "
     "bando y 25 del otro, cada una nueve casillas de 8x8. Son los mismos "
     "dibujos con dos tablas de color distintas. El cesped de detras es el "
     "tile 0x01, el mismo con el que el mapa llena el campo.",
     "The 51 player poses, taken from the patch tree: 26 for one side and 25 "
     "for the other, each of them nine 8x8 tiles. They are the same drawings "
     "with two different colour tables. The grass behind is tile 0x01, the "
     "same one the map fills the pitch with."),

    ("titulo.png",
     "La pantalla de titulo con su menu, montada paso a paso como la monta el "
     "cartucho. El rotulo grande no es una imagen guardada: son cinco filas "
     "de catorce patrones CONSECUTIVOS que 0x4CD3 estampa desde el 0x40. "
     "Cotejada contra la VRAM del emulador: cero bytes distintos en las tres "
     "tablas.",
     "The title screen with its menu, assembled step by step the way the "
     "cartridge does it. The big logo is not a stored image: it is five rows "
     "of fourteen CONSECUTIVE patterns that 0x4CD3 stamps from 0x40 on. "
     "Checked against the emulator's VRAM: zero bytes different across all "
     "three tables."),

    ("titulo_football.png",
     "La misma pantalla, montada desde la OTRA compilacion: Konami's Football, "
     "el mismo cartucho RC-732 con otro nombre. De sus 9.755 instrucciones "
     "solo una es distinta a las de Soccer, y es justo la que dice cuantas "
     "filas de tiles mide este rotulo: cinco en Soccer, cuatro aqui. Cotejada "
     "contra la VRAM del emulador: cero bytes distintos en las tres tablas.",
     "The same screen, built from the OTHER build: Konami's Football, the same "
     "RC-732 cartridge under another name. Of its 9,755 instructions only one "
     "differs from Soccer's, and it is exactly the one saying how many rows of "
     "tiles this logo is tall: five in Soccer, four here. Checked against the "
     "emulator's VRAM: zero bytes different across all three tables."),

    ("fuente.png",
     "Los 44 tiles de la fuente, del 0x10 al 0x3B, puestos en fila para "
     "poder mirarlos. El reparto explica los rotulos: las diez cifras "
     "arrancan en el 0x10, el 0x20 es el guion que separa los dos goles del "
     "marcador, las letras van del 0x21 al 0x3A y el 0x3B es el rombo con el "
     "que se dibuja a mano el marco de la pantalla final.",
     "The 44 tiles of the font, from 0x10 to 0x3B, laid out in a row so they "
     "can be looked at. The layout explains the labels: the ten digits start "
     "at 0x10, 0x20 is the dash between the two goal counts, the letters run "
     "from 0x21 to 0x3A, and 0x3B is the diamond the final screen's frame is "
     "hand-drawn with."),
]

NOMBRE = "Konami's Soccer"

ANIO = 1985

REPOSITORIO = 'https://github.com/antxiko/KonamisSoccer-disassembly'
CODIGO = 20116
COMENTARIOS = 3561
DATOS = 12652
DENSIDAD = '36,5'
DENSIDAD_EN = '36.5'
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'
INSTRUCCIONES = 9755
RUTINAS = 1213

EDITOR = 'Konami'

PORTADA = {
    'es': dict(
        titulo="Konami's Soccer - desensamblado comentado",
        claim='Un futbol de 1985 que <b>pita el fuera de juego</b> -y solo del nivel 3 en adelante cuando juegas contra la maquina-, doce jugadores que no son sprites sino parches de tres por tres casillas sobre un campo de ochenta columnas guardado en la RAM, y una punteria que no se calcula: se consulta en dos tablas.',
        ficha=['Konami - <b>(c) Konami 1985</b>', 'Cartucho <b>RC-732</b>, 32 KB', 'MSX1 - <b>paginas 1 y 2</b>', 'Volcado <b>b9536809...</b>'],
        h_num='El cartucho en cifras',
        cifras=[('100 %', 'del binario explicado'), ('1213', 'rutinas con nombre'), ('36,5 %', 'del listado comentado'), ('20.116', 'bytes de codigo'), ('12.652', 'bytes de datos'), ('0', 'bytes sin identificar')],
        pie_leg='Esto es trabajo de documentacion y preservacion: el codigo y los graficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.',
        aviso='<b>Aqui no hay ninguna captura.</b> Todas las imagenes estan <b>dibujadas desde los bytes de la ROM</b>, ejecutando en Python el descompresor y el interprete de rotulos que corre el Z80, y <b>cotejadas byte a byte contra la VRAM de openMSX</b>: el titulo da cero diferencias y el campo tambien. El listado y las cifras se reproducen con <code>make</code>, y el reensamblado devuelve la ROM <b>byte a byte</b>.',
    ),
    'en': dict(
        titulo="Konami's Soccer - a commented disassembly",
        claim='A 1985 football game that <b>calls offside</b> -and only from level 3 up when you play the machine-, twelve players that are not sprites but three-by-three tile patches over an eighty-column pitch held in RAM, and an aim that is never computed: it is looked up in two tables.',
        ficha=['Konami - <b>(c) Konami 1985</b>', 'An <b>RC-732</b> 32 KB cartridge', 'MSX1 - <b>pages 1 and 2</b>', 'Dump <b>b9536809...</b>'],
        h_num='The cartridge in numbers',
        cifras=[('100%', 'of the binary explained'), ('1213', 'named routines'), ('36.5%', 'of the listing commented'), ('20,116', 'bytes of code'), ('12,652', 'bytes of data'), ('0', 'bytes unidentified')],
        pie_leg='This is documentation and preservation work: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.',
        aviso="<b>Not one capture here.</b> Every picture is <b>drawn from the bytes of the ROM</b>, by running in Python the same decompressor and label interpreter the Z80 runs, and then <b>checked byte for byte against openMSX's VRAM</b>: the title screen comes out with zero differences, and so does the pitch. The listing and the numbers are reproducible with <code>make</code>, and reassembling gives back the ROM <b>byte for byte</b>.",
    ),
}

# La portada: las cifras y el pie tal como estaban
for _i, _c in {'es': ([('100 %', 'del binario explicado'), ('1213', 'rutinas con nombre'), ('36,5 %', 'del listado comentado'), ('20.116', 'bytes de codigo'), ('12.652', 'bytes de datos'), ('0', 'bytes sin identificar')], 'El cartucho en cifras', 'Esto es trabajo de documentacion y preservacion: el codigo y los graficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.'), 'en': ([('100%', 'of the binary explained'), ('1213', 'named routines'), ('36.5%', 'of the listing commented'), ('20,116', 'bytes of code'), ('12,652', 'bytes of data'), ('0', 'bytes unidentified')], 'The cartridge in numbers', 'This is documentation and preservation work: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.')}.items():
    PORTADA[_i]["cifras"] = _c[0]
    PORTADA[_i]["h_num"] = _c[1]
    PORTADA[_i]["pie_leg"] = _c[2]
PORTADA['es']['aviso'] = '<b>Aqui no hay ninguna captura.</b> Todas las imagenes estan <b>dibujadas desde los bytes de la ROM</b>, ejecutando en Python el descompresor y el interprete de rotulos que corre el Z80, y <b>cotejadas byte a byte contra la VRAM de openMSX</b>: el titulo da cero diferencias y el campo tambien. El listado y las cifras se reproducen con <code>make</code>, y el reensamblado devuelve la ROM <b>byte a byte</b>.'
PORTADA['en']['aviso'] = "<b>Not one capture here.</b> Every picture is <b>drawn from the bytes of the ROM</b>, by running in Python the same decompressor and label interpreter the Z80 runs, and then <b>checked byte for byte against openMSX's VRAM</b>: the title screen comes out with zero differences, and so does the pitch. The listing and the numbers are reproducible with <code>make</code>, and reassembling gives back the ROM <b>byte for byte</b>."

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
     ('THE-PICTURES.html', 'LAS-IMAGENES.html', 'What the cartridge draws', 'Lo que el cartucho dibuja',
      'every picture drawn from the ROM, with its caption',
      'todas las im&aacute;genes dibujadas desde la ROM, con su pie'),
     ('THE-MUSIC.html', 'LA-MUSICA.html', 'The music', 'La m&#250;sica',
      'the tunes, from its own sound engine',
      'las m&uacute;sicas, de su propio motor de sonido')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the cartridge, the code and the emulator',
      'empezar, el cartucho, el c&oacute;digo y el emulador'),
     ('THE-OTHER-BUILD.html', 'LA-OTRA-COMPILACION.html', "The other build: Konami's Football", "La otra compilaci&#243;n: Konami's Football",
      "the same cartridge also came out as Konami's Football",
      "el mismo cartucho sali&#243; tambi&#233;n como Konami's Football")],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'IN-THE-EMULATOR.html': 'UNDER-THE-HOOD.html',
    'EN-EL-EMULADOR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CARTRIDGE.html': 'UNDER-THE-HOOD.html',
    'EL-CARTUCHO.html': 'POR-DENTRO.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
}

LOGOTIPO = 'rotulo.png'

PIE_LEGAL = {'es': "<em>Konami's Soccer</em> lo publico Konami para MSX en 1985; su numero de catalogo es RC-732 y son 32 KB. Todos los derechos sobre el juego siguen siendo de sus titulares. Este trabajo es de preservacion, estudio y documentacion, y la imagen del cartucho no se distribuye.", 'en': "<em>Konami's Soccer</em> was published by Konami for the MSX in 1985; its catalogue number is RC-732 and it is 32 KB. All rights in the game remain with their holders. This is preservation, study and documentation work, and the cartridge image is not distributed."}
