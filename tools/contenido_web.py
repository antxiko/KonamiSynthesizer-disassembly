#!/usr/bin/env python3
"""EL CONTENIDO de la web de este cartucho: lo unico que es de este programa.

md2html.py y make_web.py son la maquinaria y no llevan dentro el nombre de
ningun juego: lo leen de aqui.

Las cifras estan medidas sobre este cartucho: CODIGO y DATOS los imprime
tools/presupuesto.py (make sanity); INSTRUCCIONES y COMENTARIOS, tools/
densidad.py (make densidad), que da tambien RUTINAS.
"""

NOMBRE = "Konami's Synthesizer"
CATALOGO = "RC-741"
ANIO = 1986
REPOSITORIO = "https://github.com/antxiko/KonamiSynthesizer-disassembly"

CODIGO = 16229
DATOS = 16539
RUTINAS = 1187
INSTRUCCIONES = 8637
COMENTARIOS = 3767


def densidad(idioma):
    """El porcentaje comentado, con la coma o el punto de cada idioma."""
    d = "%.1f" % (100.0 * COMENTARIOS / INSTRUCCIONES)
    return d.replace(".", ",") if idioma == "es" else d


PIE_LEGAL = {
    "es": "<em>Konami's Synthesizer</em> lo public&oacute; Konami para MSX en "
          "1986; su n&uacute;mero de cat&aacute;logo es RC-741 y son 32 KB con "
          "un DAC. Todos los derechos sobre el programa siguen siendo de sus "
          "titulares. Este trabajo es de preservaci&oacute;n, estudio y "
          "documentaci&oacute;n, y la imagen del cartucho no se distribuye.",
    "en": "<em>Konami's Synthesizer</em> was published by Konami for the MSX in "
          "1986; its catalogue number is RC-741 and it is 32 KB with a DAC. All "
          "rights in the program remain with their holders. This is "
          "preservation, study and documentation work, and the cartridge image "
          "is not distributed.",
}

PORTADA = {
    "es": dict(
        titulo="Konami's Synthesizer (MSX) - desensamblado comentado",
        claim="Un sintetizador que calcula cada nota muestra a muestra en el "
              "Z80 y la toca por un DAC de 8 bits: catorce ondas, "
              "diecis&eacute;is timbres, tres envolventes, un filtro con "
              "resonancia y un teclado de 48 teclas. Todo dibujado desde la ROM, "
              "y el sonido reconstruido byte a byte.",
        ficha=["Konami - <b>(c) Konami 1986</b>",
               "Cartucho <b>RC-741</b> de 32 KB con DAC", "<b>MSX</b>",
               "Volcado <b>a2eea29f...</b>"],
        aviso="<b>Aqu&iacute; no hay ninguna captura.</b> Todas las "
              "im&aacute;genes est&aacute;n <b>dibujadas desde los bytes de la "
              "ROM</b> con las tablas del propio cartucho: los logotipos, el "
              "t&iacute;tulo, las siete pantallas y los diecis&eacute;is TONE "
              "EDIT, y las catorce ondas. Veintitr&eacute;s pantallas est&aacute;n "
              "<b>cotejadas contra openMSX</b> byte a byte, con 0 diferencias. "
              "El sonido sale de un motor escrito de nuevo que da los "
              "diecis&eacute;is timbres iguales a los del cartucho, y lo que "
              "llega al DAC est&aacute; cotejado: 22.273 bytes, 0 distintos. El "
              "listado y las cifras se reproducen con <code>make</code>, y el "
              "reensamblado devuelve la ROM <b>byte a byte</b>.",
    ),
    "en": dict(
        titulo="Konami's Synthesizer (MSX) - a commented disassembly",
        claim="A synthesizer that computes every note sample by sample on the "
              "Z80 and plays it through an 8-bit DAC: fourteen waves, sixteen "
              "tones, three envelopes, a resonant filter and a 48-key "
              "keyboard. All drawn from the ROM, and the sound rebuilt byte for "
              "byte.",
        ficha=["Konami - <b>(c) Konami 1986</b>",
               "An <b>RC-741</b> 32 KB cartridge with a DAC", "<b>MSX</b>",
               "Dump <b>a2eea29f...</b>"],
        aviso="<b>Not one capture here.</b> Every picture is <b>drawn from "
              "the bytes of the ROM</b> with the cartridge's own tables: the "
              "logos, the title, the seven screens and the sixteen TONE EDITs, "
              "and the fourteen waves. Twenty-three screens are <b>checked "
              "against openMSX</b> byte for byte, with 0 differences. The sound "
              "comes from a rewritten engine that gives the sixteen tones "
              "identical to the cartridge's, and what reaches the DAC is "
              "checked: 22,273 bytes, 0 different. The listing and the numbers "
              "are reproducible with <code>make</code>, and reassembling gives "
              "back the ROM <b>byte for byte</b>.",
    ),
}


# La cabecera: el rotulo 新世SIZER, dibujado desde la ROM (tools/imagenes.py)
LOGOTIPO = "rotulo.png"
GALERIA = [
    ("titulo.png",
     "El t&iacute;tulo: el r&oacute;tulo (133 tiles de <code>0x9E97</code>, "
     "pintados a pinceladas), PUSH SPACE KEY y el (c) KONAMI 1986 de "
     "<code>0xBE75</code>. Cotejado contra openMSX: 0 diferencias.",
     "The title: the logo (133 tiles from <code>0x9E97</code>, painted in "
     "strokes), PUSH SPACE KEY and the (c) KONAMI 1986 from "
     "<code>0xBE75</code>. Checked against openMSX: 0 differences."),
    ("tone-01.png",
     "TONE EDIT con el timbre 1, EBASS1: los 29 campos pintados desde los 32 "
     "bytes de <code>0xA3AA</code>, las cifras, las barras y los conmutadores. "
     "Cotejado: 0 diferencias.",
     "TONE EDIT with tone 1, EBASS1: the 29 fields drawn from the 32 bytes at "
     "<code>0xA3AA</code>, the digits, the bars and the switches. Checked: 0 "
     "differences."),
    ("tone-edit.png",
     "Los diecis&eacute;is TONE EDIT, uno por timbre de f&aacute;brica. Los "
     "diecis&eacute;is cotejados: 0 diferencias.",
     "The sixteen TONE EDITs, one per factory tone. All sixteen checked: 0 "
     "differences."),
    ("wave.png",
     "WAVE EDIT con la onda del usuario del timbre 1, el seno de "
     "<code>0x7200</code> trazado columna a columna como lo traza "
     "<code>0xB0AB</code>. Cotejado: 0 diferencias.",
     "WAVE EDIT with tone 1's user wave, the sine from <code>0x7200</code> "
     "traced column by column the way <code>0xB0AB</code> traces it. Checked: "
     "0 differences."),
    ("syn.png",
     "SYN: el teclado dibujado (<code>0x925A</code>), la nota de cada tecla "
     "seg&uacute;n el LAYOUT y el cursor de la s&iacute;ntesis. Cotejado: 0 "
     "diferencias.",
     "SYN: the drawn keyboard (<code>0x925A</code>), each key's note from the "
     "LAYOUT and the synthesis cursor. Checked: 0 differences."),
    ("play.png",
     "PLAY: el mismo teclado con la mano. Cotejado: 0 diferencias.",
     "PLAY: the same keyboard with the hand. Checked: 0 differences."),
    ("file.png",
     "FILE MODE con las opciones de f&aacute;brica, TAPE, SAVE y TONE, y la "
     "flecha en OK. Cotejado: 0 diferencias.",
     "FILE MODE with the factory options, TAPE, SAVE and TONE, and the arrow on "
     "OK. Checked: 0 differences."),
    ("ondas.png",
     "Las catorce ondas del oscilador, 256 muestras con signo cada una, de "
     "<code>0x7200</code> a <code>0x8000</code>.",
     "The fourteen oscillator waves, 256 signed samples each, from "
     "<code>0x7200</code> to <code>0x8000</code>."),
    ("logotipo-konami.png",
     "El logotipo de Konami que se destapa l&iacute;nea a l&iacute;nea al "
     "encender (<code>0x45B9</code>, <code>0x4585</code>). Cotejado: 0 "
     "diferencias.",
     "The Konami logo uncovered line by line at power-on (<code>0x45B9</code>,"
     " <code>0x4585</code>). Checked: 0 differences."),
]
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'

EDITOR = 'Konami'

# La portada: las cifras y el pie tal como estaban
for _i, _c in {'es': ([('100 %', 'del binario explicado'), ('1.187', 'rutinas con nombre'), ('43,6 %', 'del listado comentado'), ('16.229', 'bytes de código'), ('16.539', 'bytes de datos'), ('0', 'bytes sin identificar')], 'El cartucho en cifras', 'Esto es trabajo de documentación y preservación: el código y los gráficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.'), 'en': ([('100%', 'of the binary explained'), ('1,187', 'named routines'), ('43.6%', 'of the listing commented'), ('16,229', 'bytes of code'), ('16,539', 'bytes of data'), ('0', 'bytes unidentified')], 'The cartridge in numbers', 'This is documentation and preservation work: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.')}.items():
    PORTADA[_i]["cifras"] = _c[0]
    PORTADA[_i]["h_num"] = _c[1]
    PORTADA[_i]["pie_leg"] = _c[2]

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The program', 'El programa',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
     ('THE-PICTURES.html', 'LAS-IMAGENES.html', 'What the cartridge draws', 'Lo que el cartucho dibuja',
      'every picture drawn from the ROM, with its caption',
      'todas las im&aacute;genes dibujadas desde la ROM, con su pie')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the cartridge, the code and the emulator',
      'empezar, el cartucho, el c&oacute;digo y el emulador')],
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
