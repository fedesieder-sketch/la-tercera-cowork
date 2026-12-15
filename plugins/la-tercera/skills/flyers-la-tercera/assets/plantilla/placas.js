// Textos y encuadres de las placas. Título: [texto, negrita?, ancho en px (opcional)] por línea.
// Estructura (pedido del usuario, 2026-11-15): 2 posteos de 3 placas cada uno; "300 familias" en la
// primera placa de los dos; "pueden aportar" (no "juntar").
const FOTOS = {
  plato: { archivo: 'pasar-plato.jpg', sz: 'auto 140%', pos: '80% 100%' },
  olla:  { archivo: 'olla-fuego.jpg',  sz: '190% auto', pos: '0% 88%' },
};
const FAMILIAS = 'Queremos que <b class="acento">300 familias</b> de Bariloche tengan su cena navideña.';
const PLACAS = {
  // Post 1
  '1-1': { foto: 'plato', flecha: true,
           titulo: [['Ninguna familia'], ['sin cena', 1]],
           bajada: FAMILIAS },
  '1-2': { foto: 'plato', pos: '35% 30%', semilla: 12, flecha: true,
           titulo: [['$25.000', 0, 520], ['una cena', 1]],
           bajada: 'Es lo que cuesta que una familia cene esta Navidad.<br>Si podés aportar más, suma.',
           alias: true },
  '1-3': { foto: 'plato', pos: '60% 60%', semilla: 23, pie: true,
           titulo: [['Una cena navideña también'], ['puede armarse', 0, 470], ['entre muchxs', 1]],
           cuentas: [['Entre 2:', '$12.500 c/u'], ['Entre 5:', '$5.000 c/u']] },
  // Post 2
  '2-1': { foto: 'olla', flecha: true, abajo: 330, izq: 70, bajadaTam: 50,
           titulo: [['¿Y si invitan', 0, 470], ['una cena de Navidad'], ['entre varixs?', 1]],
           bajada: FAMILIAS },
  '2-2': { foto: 'olla', pos: '30% 100%', semilla: 52, centro: true,
           titulo: [['Tu laburo,', 1, 640], ['tu familia', 1, 640], ['o tus amigxs', 1, 840], ['pueden aportar una cena navideña', 0, 840]],
           alias: true },

  // Stories 1080x1920 (render con fmt=story; ids con "s"). Cada una se sostiene sola (pedido del usuario,
  // 2026-11-15): nombre de la campaña, 300 familias, $25.000 = una cena y el alias en todas.
  's1': { foto: 'plato', alias: true, bajadaTam: 48,
          titulo: [['Ninguna familia'], ['sin cena', 1]],
          bajada: 'Queremos que <b class="acento">300 familias</b> de Bariloche tengan su cena navideña. Cada cena cuesta <b class="acento">$25.000</b>.' },
  's2': { foto: 'plato', pos: '35% 30%', semilla: 12, alias: true, bajadaTam: 46, etiqueta: 'Ninguna familia sin cena',
          titulo: [['$25.000', 0, 520], ['una cena', 1]],
          bajada: 'Es lo que cuesta la cena navideña de una familia. Queremos llegar a <b class="acento">300 familias</b> de Bariloche. Si podés aportar más, suma.' },
  's3': { foto: 'plato', pos: '60% 60%', semilla: 23, alias: true, bajadaTam: 46, etiqueta: 'Ninguna familia sin cena',
          titulo: [['Una cena navideña también'], ['puede armarse', 0, 470], ['entre muchxs', 1]],
          bajada: 'Cada cena cuesta <b class="acento">$25.000</b> y queremos que <b class="acento">300 familias</b> de Bariloche tengan la suya.',
          cuentas: [['Entre 2:', '$12.500 c/u'], ['Entre 5:', '$5.000 c/u']] },
  's4': { foto: 'olla', izq: 70, alias: true, bajadaTam: 48, etiqueta: 'Ninguna familia sin cena',
          titulo: [['¿Y si invitan', 0, 470], ['una cena de Navidad'], ['entre varixs?', 1]],
          bajada: 'Queremos que <b class="acento">300 familias</b> de Bariloche tengan su cena navideña. Cada cena cuesta <b class="acento">$25.000</b>.' },
  's5': { foto: 'olla', pos: '30% 100%', semilla: 52, alias: true, bajadaTam: 46, etiqueta: 'Ninguna familia sin cena',
          titulo: [['Tu laburo', 1], ['puede aportar una cena navideña']],
          bajada: 'Con <b class="acento">$25.000</b> entre todxs, una de las <b class="acento">300 familias</b> de Bariloche tiene su cena navideña.' },
  's6': { foto: 'olla', pos: '0% 45%', semilla: 74, alias: true, bajadaTam: 46, etiqueta: 'Ninguna familia sin cena',
          titulo: [['Tu familia', 1], ['puede aportar una cena navideña']],
          bajada: 'Con <b class="acento">$25.000</b> entre todxs, una de las <b class="acento">300 familias</b> de Bariloche tiene su cena navideña.' },
  's7': { foto: 'plato', pos: '10% 70%', semilla: 85, alias: true, bajadaTam: 46, etiqueta: 'Ninguna familia sin cena',
          titulo: [['Tus amigxs', 1], ['pueden aportar una cena navideña']],
          bajada: 'Con <b class="acento">$25.000</b> entre todxs, una de las <b class="acento">300 familias</b> de Bariloche tiene su cena navideña.' },
  's8': { foto: 'plato', pos: '50% 40%', semilla: 96, alias: true, bajadaTam: 46, etiqueta: 'Ninguna familia sin cena',
          titulo: [['Yo ya aporté', 0, 560], ['una cena', 1]],
          bajada: 'Para que <b class="acento">300 familias</b> de Bariloche tengan su cena navideña. Una cena cuesta <b class="acento">$25.000</b>, y entre varixs también se puede.' },
};
