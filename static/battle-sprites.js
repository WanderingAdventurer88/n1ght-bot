/* N1GHT giveaway battle — temné pixel postavičky V2 (schválený návrh:
   detailný pixel art, vrstvené tieňovanie, rim light, svietiace
   oči a zbrane; subovia podľa tieru 1-3 v zlatom brnení).
   Čistý JS, žiadne externé súbory. Integrácia v giveaway-battle.html:
     <script src="battle-sprites.js"></script>
     window.N1GHTSprites.draw(ctx, f, now, alpha);
   ctx je v svetových súradniciach 1280×720, f.y = nohy postavičky,
   výška postavičky je približne f.size * 2.28. Menovku nekreslíme. */
(function () {
  "use strict";

  var CLASSES = ["knight", "ninja", "mage", "robot",
                 "archer", "viking", "pirate", "ghost"];
  var RANGED = { mage: 1, archer: 1, robot: 1, ninja: 1, ghost: 1 };

  /* Temný pixel štýl V2: menšia postavička, veľká hlava, bohaté
     detaily, tmavé obrysy, tieňovanie zhora zľava + farebný rim
     light na pravej/hornej hrane a svietiace oči/zbrane.
     Sprite mriežka 32×45, mapa tela 32 riadkov (hlava + trup),
     nohy/ruky sa dokresľujú podľa pózy (beh, blok, útok…). */
  var SW = 32, SH = 45, CX = 16;

  function clamp(v, a, b) { return v < a ? a : (v > b ? b : v); }
  function lerp(a, b, t) { return a + (b - a) * t; }
  function q(v, step) { return Math.round(v / step) * step; } // kvantovanie

  /* ---------------------------------------------------------- farby */
  function parseHex(hex) {
    var h = String(hex || "#888888").replace("#", "");
    if (h.length === 3) h = h[0] + h[0] + h[1] + h[1] + h[2] + h[2];
    var n = parseInt(h, 16);
    if (!isFinite(n)) n = 0x888888;
    return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
  }
  function toHex(c) {
    function p(v) {
      v = clamp(Math.round(v), 0, 255).toString(16);
      return v.length < 2 ? "0" + v : v;
    }
    return "#" + p(c[0]) + p(c[1]) + p(c[2]);
  }
  function mix(c, target, t) {
    return [lerp(c[0], target[0], t), lerp(c[1], target[1], t),
            lerp(c[2], target[2], t)];
  }
  var WHITE = [255, 255, 255], BLACK = [12, 8, 10];
  function lighten(c, t) { return mix(c, WHITE, t); }
  function darken(c, t) { return mix(c, BLACK, t); }
  function desat(c, t) {
    var g = 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2];
    return mix(c, [g, g, g], t);
  }

  /* Temné kanonické farby tried podľa návrhu V2: rytier oceľovo
     sivý s červeným krížom a žiarou, ninja takmer čierny s ružovou
     šatkou, mág hlboko fialový, robot kovovo sivý s cyan jadrom,
     lukostrelec tmavozelený, viking koža/kožušina, pirát bordový
     so zlatými lemami, duch bledomodrý priehľadný. Farba hráča je
     len malý akcent. Subovia (tier 1-3) majú zlaté brnenie, čím
     vyšší tier, tým plnšie a jasnejšie zlato. */
  var CLASS_STYLE = {
    knight: { main: [122, 135, 155], cloth: [38, 48, 78],
              eye: "#ff3b47", glow: "#ff4655", rim: [99, 230, 255] },
    ninja:  { main: [36, 42, 66],    cloth: [22, 26, 44],
              eye: "#ff5da2", glow: "#ff5da2", rim: [178, 107, 255] },
    mage:   { main: [88, 50, 152],   cloth: [50, 27, 94],
              eye: "#d3a6ff", glow: "#b26bff", rim: [139, 233, 255] },
    robot:  { main: [104, 117, 133], cloth: [36, 46, 60],
              eye: "#4fe3f2", glow: "#35d6ea", rim: [79, 227, 242] },
    archer: { main: [33, 92, 56],    cloth: [92, 62, 36],
              eye: "#ffd75e", glow: "#9be15d", rim: [125, 255, 176] },
    viking: { main: [112, 72, 40],   cloth: [72, 47, 27],
              eye: "#ff5a3c", glow: "#ff7a3c", rim: [255, 196, 107] },
    pirate: { main: [102, 33, 47],   cloth: [42, 29, 33],
              eye: "#ffd75e", glow: "#4fe3f2", rim: [99, 230, 255] },
    ghost:  { main: [164, 182, 200], cloth: [112, 134, 156],
              eye: "#4fe3f2", glow: "#63e6ff", rim: [191, 252, 255] }
  };
  var GOLD_MIX = [0, 0.48, 0.78, 1];   // podiel zlata podľa tieru
  function tierOf(f) {
    if (!f) return 0;
    if (f.tier != null && isFinite(f.tier))
      return clamp(Math.round(f.tier), 0, 3);
    return f.gold ? 2 : 0;             // spätná kompatibilita
  }
  function makePalette(cls, color, tier, flash) {
    var base = parseHex(color);
    var style = CLASS_STYLE[cls] || CLASS_STYLE.knight;
    var gm = GOLD_MIX[clamp(tier | 0, 0, 3)];
    var armor = mix(style.main, [216, 160, 44], gm);
    var cloth = mix(style.cloth, [112, 73, 18], gm * 0.75);
    var skin = [216, 170, 130], skinD = [166, 114, 79];
    var hair = [96, 58, 28], hairD = [56, 33, 16];
    if (cls === "viking") { hair = [150, 84, 34]; hairD = [96, 52, 20]; }
    if (cls === "mage")   { hair = [196, 204, 216]; hairD = [128, 138, 156]; }
    if (cls === "pirate") { hair = [62, 42, 28]; hairD = [38, 25, 17]; }
    if (cls === "robot")  { skin = [140, 152, 168]; skinD = [92, 104, 120]; }
    if (cls === "ghost")  { skin = [205, 220, 234]; skinD = [148, 168, 190]; }
    var pal = {
      K: "#070a12", A: toHex(armor), L: toHex(lighten(armor, 0.30)),
      D: toHex(darken(armor, 0.34)), X: toHex(darken(armor, 0.58)),
      a: toHex(base), T: toHex(cloth), t: toHex(lighten(cloth, 0.26)),
      U: toHex(darken(cloth, 0.36)), S: toHex(skin), s: toHex(skinD),
      H: toHex(hair), h: toHex(hairD), W: "#dfe7ee", G: "#7d8898",
      g: "#454f5f", B: "#845631", b: "#4c3016", F: "#d8c9a8",
      f: "#a68d64", Y: "#e8b23a", C: "#4fe3f2", P: "#b26bff",
      R: "#e8323e", O: "#e86a1e", N: "#151b2a", E: style.eye,
      V: style.glow, M: toHex(style.rim), J: "#0c101c", Q: "#ffd75e"
    };
    if (cls === "ninja") pal.R = "#e83e6b";       // ružová šatka
    if (flash) {
      for (var k in pal) pal[k] = "#ffffff";
      pal.K = "#070a12"; pal.E = style.eye; pal.V = style.glow;
    }
    return pal;
  }

  /* ------------------------------------------------- sprite mapy tela
     32 riadkov × 32 znakov, '.' = priehľadné. Svetlo zhora zľava:
     L/W na ľavej a hornej strane, D/g/X na pravej a spodnej. */
  var BODY = {

  knight: [
    ".............RRRRR..............",
    "............RRRRRRR.............",
    "............RRKRRRK.............",
    "...........KKKKKKKKKK...........",
    "..........KLLLLLLLLLLK..........",
    ".........KLLAAAAAAAAADK.........",
    ".........KLAAAAAAAAAAADK........",
    ".........KAAAAAAAAAAAADK........",
    ".........KAKKKKKKKKKKADK........",
    ".........KAKKEKKKKEKKADK........",
    ".........KAKKKKKKKKKKADK........",
    ".........KAGGGGGGGGGGGDK........",
    ".........KAgKgKgKgKgKgDK........",
    ".........KAGGGGGGGGGGGDK........",
    "..........KGGGGGGGGGGK..........",
    "...........KKKKKKKKKK...........",
    "......KKKKKKKKKKKKKKKKKKKK......",
    "....KKLLLLLLKKKKKKKKDDDDDDKK....",
    "...KLLLLLLLLKAAAAAAAAADDDDDDK...",
    "...KLLLLLLLKAAAAAAAAAAADDDDDDK..",
    "....KKKKKKKKAAAAAARRAAADDKKKK...",
    "........KAAAAAAARRAAAAADK.......",
    "........KAAAAARRRRRRRAADK.......",
    "........KAAAAAAARRAAAAADK.......",
    "........KAAAAAAARRAAAAADK.......",
    "........KLAAAAAARRAAAAADK.......",
    "........KLAAAAAAAAAAAAADK.......",
    ".......KKKKKKKKKKKKKKKKKK.......",
    ".......KbbbKYYYYYYYYKbbbK.......",
    ".......KbbbKYYYYYYYYKbbbK.......",
    ".......KTTTTTTTTTTTTTTTTK.......",
    "......KTTTTTTTTTTTTTTTTTTK......",
  ],

  ninja: [
    "................................",
    "................................",
    "...........KKKKKKKKKK...........",
    "..........KRRRRRRRRRRK....RR....",
    ".........KRRRRRRRRRRRRK..RRRR...",
    ".........KRRRRRRRRRRRRKRRR......",
    ".........KTTTTTTTTTTTTK.........",
    ".........KTTTTTTTTTTTTK.........",
    ".........KSSSSSSSSSSSSK.........",
    ".........KSSSEEESSEESSK.........",
    ".........KSSSSSSSSSSSSK.........",
    ".........KSSSSSSSSSSSSK.........",
    ".........KTTTTTTTTTTTTK.........",
    "..........KTTTTTTTTTTK..........",
    "...........KKKKKKKKKK...........",
    "......KKKKKKKKKKKKKKKKKKKK......",
    "....KKTTTTTTKKKKKKKKDDDDDDKK....",
    "...KTTTTTTTTKAAAAAAAAADDDDDDK...",
    "...KTTTTTTTKAAAAAAAAAAADDDDDDK..",
    "....KKKKKKKKAAAARRRRAAADDKKKK...",
    "........KAAAAAARRRRRAAADK.......",
    "........KAAAAARRRRRAAAADK.......",
    "........KAAAARRRRRAAAAADK.......",
    "........KAAARRRRRAAAAAADK.......",
    "........KARRRRRAAAAAAAADK.......",
    "........KLAAAAAAAAAAAAADK.......",
    ".......KKKKKKKKKKKKKKKKKK.......",
    ".......KRRRKYYYYYYYYKRRRK.......",
    ".......KRRRKYYYYYYYYKRRRK.......",
    ".......KTTTTTTTTTTTTTTTTK.......",
    "......KTTTTTTTTTTTTTTTTTTK......",
    "......KTTTTKTTTTTTTTKTTTTK......",
  ],

  mage: [
    "................KKKK............",
    "...............KLLAAK...........",
    "..............KLLAAAADK.........",
    ".............KLLAAAAADDK........",
    "............KLLAAAAAADDDK.......",
    "...........KLLAAAAAAADDDDK......",
    "..........KLLAAAAAAAADDDDK......",
    ".....KKKKKKKKKKKKKKKKKKKKKKK....",
    "....KLLLLLLLLLLLLLLLDDDDDDDK....",
    ".....KKKKKKKKKKKKKKKKKKKKKK.....",
    "..........KSSSSSSSSSSSSK........",
    "..........KSSEESSSSEESSK........",
    "..........KSSSSSSSSSSSSK........",
    "..........KFFFFFFFFFFFFK........",
    ".........KFFFFFFFFFFFFFFK.......",
    ".........KFFFFFFFFFFFFFFK.......",
    "......KKKKKFFFFFFFFFFFFKKKKK....",
    "....KKTTTTTKFFFFFFFFFFKDDDDKK...",
    "...KTTTTTTTKFFFFFFFFFFKDDDDDDK..",
    "...KTTTTTTTKFFFFFFFFFFKDDDDDDK..",
    "....KKKKKKKKKFFFFFFFFKKKKKKK....",
    "........KTTTTFFFFFFTTTTTDK......",
    "........KTTTTtFFFFTTTTTTDK......",
    "........KTTTTtFFFTFTTTTTDK......",
    "........KTTTTtTTTTTTTTTDK.......",
    "........KTTtTTTTTTTTTTTDK.......",
    "........KTTtTTTTTTTTTTTDK.......",
    ".......KKKKKKKKKKKKKKKKKK.......",
    ".......KbbbKYYYYYYYYKbbbK.......",
    ".......KbbbKYYYYYYYYKbbbK.......",
    ".......KTTTTTTTTTTTTTTTTK.......",
    "......KTTTTTTTTTTTTTTTTTTK......",
  ],

  robot: [
    "...............KK...............",
    "...............KCK..............",
    "...............KK...............",
    "...............GG...............",
    "..........KKKKKKKKKKKK..........",
    ".........KWWWWWWWWWWGGK.........",
    "........KWWWWWWWWWWWWGGK........",
    "........KWKKKKKKKKKKKKgK........",
    "........KWKEEKKKKKKEEKgK........",
    "........KWKEEKKKKKKEEKgK........",
    "........KWWKKKKKKKKKKggK........",
    "........KWWGGGGGGGGGGgK.........",
    "........KWGgKgKgKgKgKggK........",
    ".........KWWGGGGGGGGgK..........",
    "..........KKKKKKKKKKKK..........",
    "......KKKKKKKKKKKKKKKKKKKK......",
    "....KKLLLLLLKKKKKKKKDDDDDDKK....",
    "...KLLLLLLLLKAAAAAAAAADDDDDDK...",
    "...KLLLLLLLKAAAAAAAAAAADDDDDDK..",
    "....KKKKKKKAAAKKKKKKAAADDKKKK...",
    "........KAAAAAKCCCCKAAAADK......",
    "........KAAAAAKCCCCKAAAADK......",
    "........KAAAAAKKKKKKAAAADK......",
    "........KAAAAAAAAAAAAAADK.......",
    "........KLAAAAAAAAAAAAADK.......",
    "........KLAAAAAAAAAAAAADK.......",
    ".......KKKKKKKKKKKKKKKKKK.......",
    ".......KYKKYKKYYYYKKYKKYK.......",
    ".......KKYKKYKKYYYYKKYKYK.......",
    ".......KTTTTTTTTTTTTTTTTK.......",
    "......KTTTTTTTTTTTTTTTTTTK......",
    "......KTTTTKTTTTTTTTKTTTTK......",
  ],

  archer: [
    "...........KKKKKKKKKK...........",
    ".........KKLLLLLLLLLLKK.........",
    "........KLLAAAAAAAAAADDK........",
    ".......KLLAAAAAAAAAAAADDDK......",
    "......KLLAAAAAAAAAAAAADDDDK.....",
    "......KLAAAAAKKKKKKKKKKADDDK....",
    ".....KAAAAAKSSSSSSSSSSKADDDK....",
    ".....KAAAAKSSSSSSSSSSSSKADDK....",
    ".....KAAAAKSSHHSSSSHHSSKADDK....",
    ".....KAAAAKSSSSSSSSSSSSKADDK....",
    ".....KAAAAKSSEESSSSEESSKADDK....",
    ".....KAAAAKSSSSSSSSSSSSKADDK....",
    "......KAAAKSSSSSSSSSSSSKADK.....",
    "......KAAAKSSSSSSSSSSSSKADK.....",
    ".......KAAKSSSSSSSSSSSSKDK......",
    ".......KKKKKKKKKKKKKKKKKK.......",
    "......KKKKKKKKKKKKKKKKKKKK......",
    "....KKTTTTTTKKKKKKKKDDDDDDKK....",
    "...KTTTTTTTTKAAAAAAAAADDDDDDK...",
    "...KTTTTTTTKAAAAAAAAAAADDDDDDK..",
    "....KKKKKKKKAAAAAYYAAAADDKKKK...",
    "........KAAAAAAAYYAAAAADK.......",
    "........KAAAAAAAAAAAAAADK.......",
    "........KAAAABBBBBBAAAADK.......",
    "........KAAAABBBBBBAAAADK.......",
    "........KLAAAAAAAAAAAAADK.......",
    "........KLAAAAAAAAAAAAADK.......",
    ".......KKKKKKKKKKKKKKKKKK.......",
    ".......KbbbKYYYYYYYYKbbbK.......",
    ".......KbbbKYYYYYYYYKbbbK.......",
    ".......KTTTTTTTTTTTTTTTTK.......",
    "......KTTTTTTTTTTTTTTTTTTK......",
  ],

  viking: [
    "..KKKK....................KKKK..",
    ".KFFFFK..................KFFFFK.",
    ".KFFFFFK...KKKKKKKKKK...KFFFFFK.",
    "..KFFFFFK.KGGGGGGGGGGK.KFFFFFK..",
    "...KFFFFKKGWWWWWWWWWWGGKFFFFK...",
    "....KKKKKWWWWWWWWWWWWKKKKK......",
    "........KAAAAAAAAAAAAK..........",
    "........KAYAAYAAYAAYAK..........",
    "........KSSSSSSSSSSSSK..........",
    "........KHHSSSSSSSSHHK..........",
    "........KSSSEESSSSEESSK.........",
    "........KSSSSSSSSSSSSK..........",
    "........KHHHHHHHHHHHHK..........",
    ".......KHHHHHHHHHHHHHHK.........",
    "......KHHHHHHHHHHHHHHHHK........",
    "....KKKHHHHHHHHHHHHHHHHKKK......",
    "..KFFFFFFKHHHHHHHHHHHHKFFFFFFK..",
    ".KFFFFFFFKHHHHHHHHHHHHKFFFFFFFK.",
    ".KFFfFFFFKHHHHHHHHHHHHKFFFFfFFFK",
    "..KKKKKKKKHHHHHHHHHHHHKKKKKKKK..",
    "........KTTTHHHHHHHHTTTDK.......",
    "........KTTTTHHHHHHTTTTDK.......",
    "........KBBBBBHHHHBBBBbK........",
    "........KBBBBBBHHBBBBBbbK.......",
    "........KBBBBBBBBBBBBBbbK.......",
    "........KLBBBBBBBBBBBBbK........",
    "........KLBBBBBBBBBBBBbK........",
    ".......KKKKKKKKKKKKKKKKKK.......",
    ".......KbbbKYYYYYYYYKbbbK.......",
    ".......KbbbKYYYYYYYYKbbbK.......",
    ".......KTTTTTTTTTTTTTTTTK.......",
    "......KTTTTTTTTTTTTTTTTTTK......",
  ],

  pirate: [
    "..........KKKKKKKKKKKK..........",
    "........KKNNNNNNNNNNNNKK........",
    "......KKNNNNNNNNNNNNNNNNKK......",
    "....KKNNNYYYYYKFFFFKYYYYYNNNKK..",
    "...KNNNNNNNNNKFKFKFKNNNNNNNNK...",
    "...KNNNNNNNNNKFFFFKNNNNNNNNK....",
    "....KKKKKKKKKKKKKKKKKKKKKKKK....",
    ".......KKKKKKKKKKKKKKKKKK.......",
    "..........KSSSSSSSSSSSSK........",
    "..........KSSSSSSSSSSSSK........",
    "..........KSKKKKSSSSSSSK........",
    "..........KSKKKKKSSEESSK........",
    "..........KSSSSSSSSSSSSK........",
    "..........KHHHHHHHHHHHHK........",
    ".........KHHHHHHHHHHHHHHK.......",
    "......KKKKKKKKKKKKKKKKKKKK......",
    "....KKLLLLLLKKFFFFFFFFFFDDDDKK..",
    "...KLLLLLLLLKFFFFFFFFFFDDDDDDK..",
    "...KLLLLLLLKFFFFFFFFFFFFDDDDDK..",
    "....KKKKKKKKFFFFFFFFFFFKKKKKK...",
    "........KAAAAAAAAAAAAAADK.......",
    "........KLAAAAAAAAAAAAADK.......",
    "........KLAAAAAAAAAAAAADK.......",
    "........KAAAAAAAAAAAAAADK.......",
    "........KLAAAAAAAAAAAAADK.......",
    "........KLAAAAAAAAAAAAADK.......",
    ".......KKKKKKKKKKKKKKKKKK.......",
    ".......KbbbKYYYYYYYYKbbbK.......",
    ".......KbbbKYYYYYYYYKbbbK.......",
    ".......KTTTTTTTTTTTTTTTTK.......",
    "......KTTTTTTTTTTTTTTTTTTK......",
    "......KTTTTKTTTTTTTTKTTTTK......",
  ],

  ghost: [
    "................................",
    "...........KKKKKKKKKK...........",
    ".........KKWWWWWWWWWWKK.........",
    "........KWWWWWWWWWWWWggK........",
    ".......KWWWWWWWWWWWWWWgggK......",
    "......KWWWWWWWWWWWWWWWWgggK.....",
    "......KWWWWWWWWWWWWWWWWgggK.....",
    "......KWWWKKKKKWWWWKKKKKWWWgggK.",
    "......KWWKKKKKKKWWKKKKKKKWWgggK.",
    "......KWWKKEEKKKWWKKEEKKKWWgggK.",
    "......KWWWKKKKKWWWWKKKKKWWWgggK.",
    "......KWWWWWWWWWWWWWWWWWWgggK...",
    "......KWWWWWWWWKKKKWWWWWWgggK...",
    "......KWWWWWWWK....KWWWWWgggK...",
    "......KWWWWWWWKKKKKKWWWWWgggK...",
    ".......KWWWWWWWWWWWWWWggK.......",
    "....KKKKWWWWWWWWWWWWWWggKKKK....",
    "...KWWWWWWWWWWWWWWWWWWgggWWWK...",
    "...KWWWWWWWWWWWWWWWWWWgggWWK....",
    "....KKKKKKKKKaaaaaaKKKKKKKKK....",
    "........KWWWWWWWWWWWWggK........",
    "........KWWWWWWWWWWWWggK........",
    "........KWWWWWWWWWWWWggK........",
    "........KWWWWWWWWWWWWggK........",
    "........KWWWWWWWWWWWWggK........",
    "........KWWWWWWWWWWWWggK........",
    "........KWWWWWWWWWWWWggK........",
    "........KWWWWWWWWWWWWggK........",
    "........KWWWWWWWWWWWWggK........",
    "........KWWWWWWWWWWWWggK........",
    "........KWWWWWWWWWWWWggK........",
    "........KWWWWWWWWWWWWggK........",
  ],
  };

  /* --------------------------------------------------- zbrane (sprity)
     Kreslené pozdĺž +x, kotva (ax,ay) = úchop v ruke. Luk je zvislý,
     kotva v strede. Jasne rozoznateľné siluety aj v malej veľkosti. */
  var WEAPONS = {
    knight: { ax: 4, ay: 4, map: [           // meč so záštitou
      ".....KK......................",
      ".....KYK.................KK..",
      ".....KYK...............KKWWK.",
      ".....KYK.KKKKKKKKKKKKKKWWWGgK",
      ".KKKKKYK.KWWWWWWWWWWWWWGGGGgK",
      ".KbbbKYK.KWWVVVVVVVVVVVggggK.",
      ".....KYK.KKKKKKKKKKKKKKKKKK..",
      ".....KYK.....................",
      ".....KK......................"
    ]},
    ninja: { ax: 3, ay: 3, map: [            // katana, mierne zakrivená
      ".........................KKK.",
      ".......................KKWWWK",
      "..KK.................KWWGGGVK",
      ".KbbK.KKKKKKKKKKKKKKWWGGGGGgK",
      ".KbbKKWWWWWWWWWWWWWWVVVVVVVg.",
      "..KK.KKKKKKKKKKKKKKKKKKKK...."
    ]},
    mage: { ax: 4, ay: 5, map: [             // palica s kryštálom
      ".........................KK..",
      "........................KPPK.",
      ".......................KPCCPK",
      "......................KPCWWCPK",
      "......................KPCWCCPK",
      ".KKKKKKKKKKKKKKKKKKKKKKPCCPK.",
      ".KbbBbbBbbBbbBbbBbbBK.KPCPPK.",
      ".KKKKKKKKKKKKKKKKKKKKK.KPPK..",
      ".........................KK..."
    ]},
    robot: { ax: 5, ay: 3, map: [            // blaster
      "......KKKKKKKKKKKKKKKK",
      ".....KGGGGGGGGGGGGGGGKKKK",
      "....KWWWWWWKKKKKKKKKGGGGK",
      ".KKKKKKKKKKKCCCCCKKKGGGGK",
      ".KgggggggggKCCCCCKggggggK",
      "....KKKKKKKKKKKKKKKggggK",
      ".....KaaK....KKKKKKKKKK",
      ".....KaaK",
      ".....KKKK"
    ]},
    archer: { ax: 7, ay: 11, map: [          // luk s tetivou
      ".......KKK",
      ".....KKBBB",
      "....KBBb..K",
      "...KBBb...K",
      "..KBBb....K",
      "..KBb.....K",
      ".KBb......K",
      ".KBb......K",
      ".KBb......K",
      "KBb.......K",
      "KBb.......K",
      "KBb.......K",
      "KBb.......K",
      "KBb.......K",
      ".KBb......K",
      ".KBb......K",
      ".KBb......K",
      "..KBb.....K",
      "..KBBb....K",
      "...KBBb...K",
      "....KBBb..K",
      ".....KKBBB",
      ".......KKK"
    ]},
    viking: { ax: 4, ay: 6, map: [           // sekera
      "..............KKKKKKKK......",
      "............KKWWWWWWWWK.....",
      "...........KWWWWGGGGGGgK....",
      "..........KWWGGGGGGGGGgK....",
      "..........KWGGGGGGGGGGVK....",
      "..........KWWGGGGGGGGgK.....",
      ".KKKKKKKKKKKWWGGGGGGgK......",
      ".KbbbbbbbbbbKWWGGGGVK.......",
      "..............KKKKKK........",
      "............................"
    ]},
    pirate: { ax: 4, ay: 5, map: [           // šabľa (cutlass)
      ".........................KKK.",
      ".......................KKWWWK",
      ".....................KWWGGGVK.",
      "...................KWWGGGVK...",
      "....KKK..........KWWGGGVK.....",
      "..KKYGGYK.KKKKKKWWGGGVK.......",
      ".KYKbbbKYK.KKWWGGGVK..........",
      ".KYKKKKKYK.KWWGGGVK...........",
      "..KKYYYKK.KWWGGGVK............",
      "....KKK..KKKKKK..............."
    ]},
    ghost: { ax: 4, ay: 6, map: [            // kosa
      "............................",
      "............................",
      "............................",
      "............................",
      "............................",
      ".KKKKKKKKKKKKKKKKKKK........",
      ".KNNNNNNNNNNNNNNNNKWWK......",
      ".................KWWVVK.....",
      "................KWWGGVK.....",
      "...............KWWGGVK......",
      "...............KWWGGVK......",
      "................KWWGgK.......",
      "................KWWGgK.......",
      ".................KWGVK.......",
      ".................KWGVK.......",
      "..................KKK........"
    ]}
  };

  var SHIELD = { ax: 7, ay: 9, map: [        // štít rytiera
    ".KKKKKKKKKKKKK.", "KAAAAAAAAAAAAAK", "KAAAAAARRAAAAAK",
    "KAAAAAARRAAAAAK", "KAAARRRRRRAAAAK", "KAAARRRRRRAAAAK",
    "KAAAAAARRAAAAAK", "KAAAAAARRAAAAAK", "KAAAAAARRAAAAAK",
    "KAAAAAARRAAAAAK", ".KAAAARRAAAAAK.", ".KAAAARRAAAAAK.",
    "..KAAARRAAAAK..", "..KAAARRAAAK...", "...KAARRAAK....",
    "...KAAAAAAK....", "....KAAAAK.....", ".....KKKK......"
  ]};

  /* ------------------------------------------------------ pózy / rámce
     Rámec určuje posun trupu (dy), polohy chodidiel a zadnej ruky.
     Beh má 8 rámcov podľa fázy anim, idle 2 (dýchanie), zvyšok sú
     bojové postoje. Súradnice v sprite pixeloch, zem = riadok 47. */
  function poseFor(frame) {
    var p = { dy: 0, near: [19, 44], far: [11, 44],
              backHand: [8, 26], sway: 0, crouch: 0 };
    if (frame === "i1") { p.dy = 1; p.backHand = [8, 27]; }
    else if (frame.charAt(0) === "r") {
      var idx = +frame.charAt(1), ph = idx / 8 * Math.PI * 2;
      var limp = frame.charAt(2) === "L";
      var s1 = Math.sin(ph), c1 = Math.cos(ph);
      var s2 = Math.sin(ph + Math.PI), c2 = Math.cos(ph + Math.PI);
      p.near = [15 + s1 * 7, 44 - Math.max(0, c1) * (limp ? 2 : 4.5)];
      p.far  = [15 + s2 * 7, 44 - Math.max(0, c2) * 4.5];
      p.dy = -Math.round(Math.abs(Math.sin(ph)) * 1.6) + (limp && s1 > 0 ? 1 : 0);
      p.backHand = [9 - s1 * 3.5, 25 - Math.abs(c1) * 1.5];
      p.sway = Math.round(s1 * 2);
    }
    else if (frame === "atk")  { p.dy = 1; p.near = [22, 44]; p.far = [7, 44]; p.backHand = [6, 23]; }
    else if (frame === "cast") { p.dy = 0; p.near = [21, 44]; p.far = [9, 44]; p.backHand = [7, 24]; }
    else if (frame === "blk")  { p.dy = 2; p.crouch = 2; p.near = [21, 44]; p.far = [9, 44]; p.backHand = [10, 23]; }
    else if (frame === "hurt") { p.dy = 1; p.near = [17, 44]; p.far = [9, 44]; p.backHand = [6, 28]; }
    else if (frame === "dodge"){ p.dy = 1; p.near = [18, 41]; p.far = [11, 42]; p.backHand = [7, 24]; }
    else if (frame === "fall") { p.dy = 0; p.near = [20, 44]; p.far = [10, 44]; p.backHand = [6, 27]; }
    return p;
  }

  /* Pixel končatina: hrubá čiara zo štvorčekov s obrysom a svetlou
     stranou. Súradnice sa kvantujú na celé pixely = retro pocit. */
  function limb(g, x1, y1, x2, y2, w, colMain, colLight, colDark, pal) {
    var steps = Math.max(2, Math.ceil(Math.hypot(x2 - x1, y2 - y1)));
    var i, t, x, y;
    g.fillStyle = pal.K; // obrys
    for (i = 0; i <= steps; i++) {
      t = i / steps;
      x = Math.round(lerp(x1, x2, t)); y = Math.round(lerp(y1, y2, t));
      g.fillRect(x - (w / 2 + 1), y - (w / 2 + 1), w + 2, w + 2);
    }
    g.fillStyle = colMain;
    for (i = 0; i <= steps; i++) {
      t = i / steps;
      x = Math.round(lerp(x1, x2, t)); y = Math.round(lerp(y1, y2, t));
      g.fillRect(x - w / 2, y - w / 2, w, w);
    }
    g.fillStyle = colLight; // svetlý pás hore zľava
    for (i = 0; i <= steps; i++) {
      t = i / steps;
      x = Math.round(lerp(x1, x2, t)); y = Math.round(lerp(y1, y2, t));
      g.fillRect(x - w / 2, y - w / 2, 1.4, 1.4);
    }
    if (colDark) {
      g.fillStyle = colDark;
      for (i = 0; i <= steps; i++) {
        t = i / steps;
        x = Math.round(lerp(x1, x2, t)); y = Math.round(lerp(y1, y2, t));
        g.fillRect(x + w / 2 - 1, y + w / 2 - 1, 1.6, 1.6);
      }
    }
  }

  function boot(g, x, y, pal, main, light) {
    x = Math.round(x); y = Math.round(y);
    g.fillStyle = pal.K;
    g.fillRect(x - 4, y - 5, 9, 6);
    g.fillStyle = main;
    g.fillRect(x - 3, y - 4, 7, 4);
    g.fillStyle = light;
    g.fillRect(x - 3, y - 4, 7, 1);
    g.fillStyle = pal.K; // podrážka
    g.fillRect(x - 4, y, 9, 1);
  }

  /* Farby končatín podľa triedy: [stehno, holeň, topánka, rukáv] */
  function limbColors(cls, pal, far) {
    var m = {
      knight: [pal.G, pal.g, pal.g, pal.D],
      ninja:  [pal.T, pal.T, pal.N, pal.T],
      mage:   [pal.T, pal.T, pal.b, pal.T],
      robot:  [pal.G, pal.g, pal.g, pal.D],
      archer: [pal.b, pal.B, pal.b, pal.A],
      viking: [pal.B, pal.b, pal.b, pal.F],
      pirate: [pal.N, pal.N, pal.b, pal.A],
      ghost:  [pal.W, pal.W, pal.W, pal.W]
    }[cls] || [pal.T, pal.T, pal.b, pal.T];
    if (far) return [pal.X === pal.A ? m[0] : shadeOf(m[0]), shadeOf(m[1]),
                     shadeOf(m[2]), shadeOf(m[3])];
    return m;
  }
  var shadeCache = {};
  function shadeOf(hex) {
    if (!shadeCache[hex]) shadeCache[hex] = toHex(darken(parseHex(hex), 0.38));
    return shadeCache[hex];
  }

  function drawMap(g, map, ox, oy, pal) {
    for (var y = 0; y < map.length; y++) {
      var row = map[y];
      for (var x = 0; x < row.length; x++) {
        var ch = row.charAt(x);
        if (ch === "." || ch === " ") continue;
        var col = pal[ch];
        if (!col) continue;
        g.fillStyle = col;
        g.fillRect(ox + x, oy + y, 1, 1);
      }
    }
  }

  /* Škrabance / poškodené brnenie pri nízkom hp (deterministické). */
  var SCRATCHES = [
    [12, 20], [13, 21], [14, 22], [18, 24], [19, 25], [11, 26],
    [12, 27], [19, 19], [20, 20], [14, 17], [16, 28], [10, 22]
  ];
  function drawScratches(g, pal, dmg, dy) {
    if (dmg <= 0) return;
    var n = dmg === 1 ? 5 : SCRATCHES.length;
    for (var i = 0; i < n; i++) {
      g.fillStyle = i % 3 === 0 ? pal.K : pal.g;
      g.fillRect(SCRATCHES[i][0], SCRATCHES[i][1] + dy, 2, 1);
      if (dmg > 1 && i % 2 === 0)
        g.fillRect(SCRATCHES[i][0] + 1, SCRATCHES[i][1] + dy + 1, 1, 1);
    }
  }

  /* Vrstvené tieňovanie + rim light: spodok a pravá strana tmavšie,
     hrana oproti priehľadnu (vpravo/hore) svieti farbou triedy.
     Beží len pri tvorbe cachovaného spritu, nie každý snímok. */
  function shadeAndRim(cv, cls, flash) {
    if (flash) return cv;
    try {
      var g = cv.getContext("2d");
      var img = g.getImageData(0, 0, cv.width, cv.height);
      var d = img.data, w = cv.width, h = cv.height;
      var rim = (CLASS_STYLE[cls] || CLASS_STYLE.knight).rim;
      var src = new Uint8ClampedArray(d);
      function alphaAt(x, y) {
        if (x < 0 || y < 0 || x >= w || y >= h) return 0;
        return src[(y * w + x) * 4 + 3];
      }
      for (var y = 0; y < h; y++) for (var x = 0; x < w; x++) {
        var i = (y * w + x) * 4;
        if (src[i + 3] < 24) continue;
        var f = 1 - 0.20 * (y / h) - (x > w / 2 ? 0.13 * (x - w / 2) / (w / 2) : 0);
        var r = src[i] * f, gg = src[i + 1] * f, b = src[i + 2] * f;
        if (alphaAt(x + 1, y) < 24 || alphaAt(x, y - 1) < 24) {
          r = lerp(r, rim[0], 0.55); gg = lerp(gg, rim[1], 0.55);
          b = lerp(b, rim[2], 0.55);
        } else if (alphaAt(x - 1, y) < 24) {
          r = lerp(r, 255, 0.16); gg = lerp(gg, 255, 0.16);
          b = lerp(b, 255, 0.16);
        }
        d[i] = r; d[i + 1] = gg; d[i + 2] = b;
      }
      g.putImageData(img, 0, 0);
    } catch (e) { /* bez pixel prístupu zostáva plochý sprite */ }
    return cv;
  }

  /* Drobné detaily tried podľa návrhu V2 (jazvy, runy, elixíry,
     panely, šípy v tulci, vrkoče, papagáj, reťaze, maska…). */
  function classDetails(g, cls, pal, dy, tier) {
    function px(x, y, c, w, h) {
      g.fillStyle = c; g.fillRect(x, y + dy, w || 1, h || 1);
    }
    if (cls === "knight") {
      px(11, 5, pal.W); px(12, 6, pal.W); px(19, 7, pal.W);   // jazvy
      px(12, 21, pal.W); px(13, 22, pal.W); px(20, 24, pal.g);
      px(6, 18, pal.Y); px(9, 18, pal.Y); px(22, 18, pal.Y);
      px(25, 18, pal.Y);                                      // nity
      px(9, 6, pal.M, 1, 7);                                  // cyan rim
    } else if (cls === "ninja") {
      px(9, 11, pal.N, 13, 4);                                // maska
      px(9, 12, pal.g, 13, 1); px(9, 14, pal.g, 13, 1);
      px(10, 20, pal.V, 1, 6); px(21, 22, pal.V, 1, 4);       // ružové lemy
    } else if (cls === "mage") {
      px(12, 23, pal.C); px(19, 25, pal.P); px(14, 27, pal.Q);
      px(13, 29, pal.C, 2, 2); px(17, 29, pal.R, 2, 2);       // elixíry
      px(21, 29, pal.C, 2, 2);
      px(15, 3, pal.Q); px(18, 5, pal.Q);                     // hviezdy na klobúku
    } else if (cls === "robot") {
      px(11, 19, pal.J, 10, 1); px(11, 25, pal.J, 10, 1);     // panely
      px(15, 20, pal.C, 2, 2); px(14, 21, pal.C); px(17, 21, pal.C);
      px(15, 22, pal.W, 2, 1);                                // cyan jadro
      px(10, 23, pal.O); px(21, 23, pal.R);                   // kontrolky
      px(8, 21, pal.J, 1, 5); px(23, 21, pal.J, 1, 5);        // káble
    } else if (cls === "archer") {
      px(4, 15, pal.W); px(6, 14, pal.W); px(8, 15, pal.W);   // hroty šípov
      px(4, 17, pal.b, 5, 8); px(4, 17, pal.R, 5, 1);         // tulec
      px(21, 1, pal.R, 3, 2); px(20, 3, pal.O, 2, 1);         // pierko
      px(15, 21, pal.C, 2, 2);                                // brošňa
    } else if (cls === "viking") {
      px(12, 14, pal.h, 1, 6); px(19, 14, pal.h, 1, 6);       // vrkoče
      px(12, 21, pal.Y); px(19, 21, pal.Y); px(15, 24, pal.Y);
      px(10, 18, pal.F, 3, 2); px(19, 18, pal.F, 3, 2);       // kožušina
    } else if (cls === "pirate") {
      px(3, 16, "#1f9d63", 3, 5); px(3, 14, "#2ecc71", 3, 3); // papagáj
      px(6, 15, pal.Y); px(4, 18, pal.R, 2, 3); px(3, 21, "#177a4c", 2, 3);
      px(21, 1, pal.C, 3, 2); px(20, 3, pal.C, 2, 1);         // pierko
      px(12, 20, pal.R, 8, 1); px(12, 22, pal.R, 8, 1);       // pruhy košele
      px(12, 24, pal.R, 8, 1);
      px(10, 12, pal.Y);                                      // náušnica
    } else if (cls === "ghost") {
      px(11, 0, pal.W, 1, 2); px(14, 0, pal.W, 1, 3);         // korunka
      px(17, 0, pal.W, 1, 3); px(20, 0, pal.W, 1, 2);
      px(15, 21, pal.C, 2, 2); px(14, 22, pal.C); px(17, 22, pal.C);
      px(10, 24, pal.g); px(12, 26, pal.g); px(20, 25, pal.g);// reťaze
      px(18, 27, pal.g);
    }
    if (tier >= 3) { px(10, 17, pal.Q); px(21, 17, pal.Q);
                     px(15, 19, pal.Q, 2, 1); }               // zlaté lemy
  }

  /* Zostavenie celého spritu (32×48) pre daný rámec. */
  function buildSprite(cls, color, tier, frame, flash, dmg) {
    var pal = makePalette(cls, color, tier, flash);
    var cv = document.createElement("canvas");
    cv.width = SW; cv.height = SH;
    var g = cv.getContext("2d");
    var pose = poseFor(frame);
    var dy = pose.dy;
    var hipY = 32 + dy;

    if (cls === "ghost") {
      /* duch: trup zo sprite mapy + vlnitý chvost namiesto nôh */
      var wave = frame.charAt(0) === "r" ? (+frame.charAt(1)) % 4
               : (frame === "i1" ? 1 : 0);
      drawMap(g, BODY.ghost, 0, dy, pal);
      for (var ty = 0; ty < 13; ty++) {
        var t = ty / 13;
        var halfW = 6.5 * (1 - t * 0.72);
        var cx = CX + Math.round(Math.sin(t * 4.2 + wave * 1.7) * 2.2 * t);
        var y = 32 + dy + ty;
        if (y > 44) break;
        for (var tx = -Math.ceil(halfW); tx <= Math.ceil(halfW); tx++) {
          if (ty > 9 && ((tx + wave) % 3 === 0)) continue; // strapce
          g.fillStyle = tx < -halfW + 1.5 ? pal.W
                      : (tx > halfW - 2 ? pal.g
                      : (tx > 0 ? pal.T : pal.W));  // vrstvy ducha
          if (tx === -Math.ceil(halfW) || tx === Math.ceil(halfW))
            g.fillStyle = pal.K;
          g.fillRect(cx + tx, y, 1, 1);
        }
      }
      classDetails(g, cls, pal, dy, tier);
      drawScratches(g, pal, dmg, dy);
      return shadeAndRim(cv, cls, flash);
    }

    /* zadná ruka (za telom) */
    var lcFar = limbColors(cls, pal, true);
    var lcNear = limbColors(cls, pal, false);
    var shFar = [9, 20 + dy], shNear = [22, 20 + dy];
    var bh = pose.backHand;
    var bElbow = [(shFar[0] + bh[0]) / 2 - 1.5, (shFar[1] + bh[1]) / 2 + 1];
    limb(g, shFar[0], shFar[1], bElbow[0], bElbow[1], 4.4,
         lcFar[3], shadeOf(lcFar[3]), null, pal);
    limb(g, bElbow[0], bElbow[1], bh[0], bh[1] + dy, 3.6,
         cls === "robot" ? pal.g : pal.s, pal.S, null, pal);

    if (cls === "mage") {
      /* mág: dlhé rúcho namiesto nôh, topánky vykukujú pri behu */
      var sway = pose.sway || 0;
      for (var ry = 0; ry < 13; ry++) {
        var rt = ry / 13;
        var rHalf = 6 + rt * 4;
        var rcx = CX + Math.round(sway * rt);
        var ryy = 32 + dy + ry;
        if (ryy > 44) break;
        for (var rx = -Math.ceil(rHalf); rx <= Math.ceil(rHalf); rx++) {
          var edge = Math.abs(rx) >= Math.ceil(rHalf);
          g.fillStyle = edge ? pal.K
            : (rx < -rHalf * 0.35 ? pal.t
            : (rx > rHalf * 0.45 ? pal.X : pal.T));
          if (ry === 12 && !edge) g.fillStyle = pal.a; // lem rúcha
          if (!edge && ry > 2 && ((rx + ry * 3) % 11 === 0))
            g.fillStyle = pal.P;               // runy na rúchu
          g.fillRect(rcx + rx, ryy, 1, 1);
        }
      }
      boot(g, pose.near[0] + sway, 44, pal, pal.b, pal.B);
      if (frame.charAt(0) === "r") boot(g, pose.far[0], 44, pal, pal.b, pal.B);
    } else {
      /* nohy: ďalšia tmavšia, bližšia svetlejšia; koleno dopredu */
      var legs = [
        { hip: [13, hipY], foot: pose.far, col: lcFar, far: true },
        { hip: [18, hipY], foot: pose.near, col: lcNear, far: false }
      ];
      for (var li = 0; li < 2; li++) {
        var leg = legs[li];
        var lift = 44 - leg.foot[1];
        var knee = [(leg.hip[0] + leg.foot[0]) / 2 + 2.2 + lift * 0.35,
                    (leg.hip[1] + leg.foot[1]) / 2 - lift * 0.18];
        limb(g, leg.hip[0], leg.hip[1], knee[0], knee[1], 5.0,
             leg.col[0], shadeOf(leg.col[0]) === leg.col[0] ? leg.col[0]
               : lightenHex(leg.col[0]), null, pal);
        limb(g, knee[0], knee[1], leg.foot[0], leg.foot[1] - 4, 4.2,
             leg.col[1], lightenHex(leg.col[1]), null, pal);
        boot(g, leg.foot[0] + 1, leg.foot[1], pal, leg.col[2],
             lightenHex(leg.col[2]));
      }
    }

    /* hlava + trup */
    drawMap(g, BODY[cls] || BODY.knight, 0, dy, pal);
    classDetails(g, cls, pal, dy, tier);
    drawScratches(g, pal, dmg, dy);
    return shadeAndRim(cv, cls, flash);
  }
  function lightenHex(hex) {
    var k = "L" + hex;
    if (!shadeCache[k]) shadeCache[k] = toHex(lighten(parseHex(hex), 0.30));
    return shadeCache[k];
  }

  /* Výrazný tmavý obrys ako v Terraria návrhu: silueta spritu
     posunutá o 1 px do štyroch strán pod samotný sprite. */
  function addOutline(cv, outlineCol) {
    var sil = document.createElement("canvas");
    sil.width = cv.width; sil.height = cv.height;
    var sg = sil.getContext("2d");
    sg.drawImage(cv, 0, 0);
    sg.globalCompositeOperation = "source-in";
    sg.fillStyle = outlineCol;
    sg.fillRect(0, 0, sil.width, sil.height);
    var out = document.createElement("canvas");
    out.width = cv.width + 2; out.height = cv.height + 2;
    var og = out.getContext("2d");
    og.drawImage(sil, 0, 1); og.drawImage(sil, 2, 1);
    og.drawImage(sil, 1, 0); og.drawImage(sil, 1, 2);
    og.drawImage(cv, 1, 1);
    out._ox = 1; out._oy = 1;
    return out;
  }

  /* ------------------------------------------------------------ cache */
  var spriteCache = {}, spriteCacheSize = 0;
  var weaponCache = {};
  function getSprite(cls, color, tier, frame, flash, dmg) {
    var key = cls + "|" + color + "|" + tier + "|" + frame +
              "|" + (flash ? 1 : 0) + "|" + dmg;
    var cv = spriteCache[key];
    if (!cv) {
      if (spriteCacheSize > 1400) { spriteCache = {}; spriteCacheSize = 0; }
      cv = addOutline(buildSprite(cls, color, tier, frame, flash, dmg), "#070a12");
      spriteCache[key] = cv; spriteCacheSize++;
    }
    return cv;
  }
  function getWeapon(cls, color, tier, flash) {
    var key = cls + "|" + color + "|" + tier + "|" + (flash ? 1 : 0);
    var cv = weaponCache[key];
    if (!cv) {
      var def = WEAPONS[cls] || WEAPONS.knight;
      var pal = makePalette(cls, color, tier, flash);
      var w = 0, i;
      for (i = 0; i < def.map.length; i++)
        w = Math.max(w, def.map[i].length);
      cv = document.createElement("canvas");
      cv.width = w; cv.height = def.map.length;
      drawMap(cv.getContext("2d"), def.map, 0, 0, pal);
      shadeAndRim(cv, cls, flash);
      cv = addOutline(cv, "#070a12");
      cv._ax = def.ax + 1; cv._ay = def.ay + 1;
      weaponCache[key] = cv;
    }
    return cv;
  }
  function getShield(color, tier, flash) {
    var key = "shield|" + color + "|" + tier + "|" + (flash ? 1 : 0);
    var cv = weaponCache[key];
    if (!cv) {
      var pal = makePalette("knight", color, tier, flash);
      cv = document.createElement("canvas");
      cv.width = 15; cv.height = SHIELD.map.length;
      drawMap(cv.getContext("2d"), SHIELD.map, 0, 0, pal);
      shadeAndRim(cv, "knight", flash);
      cv = addOutline(cv, "#070a12");
      cv._ax = SHIELD.ax + 1; cv._ay = SHIELD.ay + 1;
      weaponCache[key] = cv;
    }
    return cv;
  }

  /* --------------------------------------------------------- efekty */
  function pixelArc(g, cx, cy, radius, a0, a1, size, color, alpha) {
    var steps = 11;
    g.save();
    g.globalAlpha *= alpha;
    g.fillStyle = color;
    for (var i = 0; i <= steps; i++) {
      var t = i / steps;
      var ang = lerp(a0, a1, t);
      var s = size * (0.45 + 0.55 * Math.sin(t * Math.PI));
      var x = Math.round(cx + Math.cos(ang) * radius);
      var y = Math.round(cy + Math.sin(ang) * radius);
      g.fillRect(x - s / 2, y - s / 2, s, s);
    }
    g.restore();
  }
  function pixelStar(g, cx, cy, r, color, alpha) {
    g.save();
    g.globalAlpha *= alpha;
    g.fillStyle = color;
    g.fillRect(cx - 1, cy - 1, 2, 2);
    g.fillRect(cx - r, cy - 0.5, r * 2, 1);
    g.fillRect(cx - 0.5, cy - r, 1, r * 2);
    g.fillRect(cx - r * 0.7, cy - r * 0.7, 1.4, 1.4);
    g.fillRect(cx + r * 0.7 - 1.4, cy - r * 0.7, 1.4, 1.4);
    g.fillRect(cx - r * 0.7, cy + r * 0.7 - 1.4, 1.4, 1.4);
    g.fillRect(cx + r * 0.7 - 1.4, cy + r * 0.7 - 1.4, 1.4, 1.4);
    g.restore();
  }
  function drawArrow(g, x, y, pal) {
    g.fillStyle = pal.B;
    g.fillRect(x, y - 0.5, 13, 1.4);
    g.fillStyle = pal.W;                       // hrot
    g.fillRect(x + 13, y - 1, 2, 2.4);
    g.fillRect(x + 15, y - 0.5, 1.6, 1.4);
    g.fillStyle = pal.a;                       // operenie
    g.fillRect(x - 1, y - 2, 3, 1.6);
    g.fillRect(x - 1, y + 0.6, 3, 1.6);
  }

  /* ------------------------------------------------------------ draw */
  function draw(ctx, f, now, alpha) {
    if (!ctx || !f) return;
    var cls = BODY[f.cls] ? f.cls : "knight";
    var color = f.color || "#888888";
    var tier = tierOf(f);
    var gold = tier > 0;
    var size = clamp(f.size || 40, 10, 120);
    var px = size * 2.28 / SH;                  // veľkosť jedného pixelu
    var face = f.face < 0 ? -1 : 1;
    var spawn = clamp(f.spawnT == null ? 1 : f.spawnT, 0, 1);
    var fallT = Math.max(0, f.fallT || 0);
    var fallAlpha = fallT > 0 ? clamp(1 - fallT * 1.35, 0, 1) : 1;
    if (spawn <= 0 || fallAlpha <= 0) return;
    var baseAlpha = (alpha == null ? 1 : clamp(alpha, 0, 1)) *
                    spawn * fallAlpha;
    if (baseAlpha <= 0) return;

    var attackT = Math.max(0, f.attackT || 0);
    var hitT = Math.max(0, f.hitT || 0);
    var blockT = Math.max(0, f.blockT || 0);
    var dodgeT = Math.max(0, f.dodgeT || 0);
    var fearT = Math.max(0, f.fearT || 0);
    var atkP = attackT > 0 ? clamp(1 - attackT / 0.38, 0, 1) : 0;
    var atkEase = atkP > 0 ? Math.sin(atkP * Math.PI) : 0;
    var hpFrac = f.maxHp > 0 ? clamp((f.hp == null ? f.maxHp : f.hp) /
                                     f.maxHp, 0, 1) : 1;
    var hurt = f.alive === false ? 0 : 1 - hpFrac;
    var limping = hurt > 0.62 && f.alive !== false;
    var spd = Math.hypot(f.vx || 0, f.vy || 0);
    var runAmt = f.alive === false ? 0
               : clamp(spd / 170, 0, 1) * (limping ? 0.72 : 1);
    var anim = f.anim || 0;
    var bob = f.bob || 0;
    var ranged = !!RANGED[cls];
    var flash = hitT > 0.12;
    var dmg = hurt > 0.66 ? 2 : (hurt > 0.38 ? 1 : 0);

    /* výber rámca */
    var frame;
    if (fallT > 0 || f.alive === false) frame = "fall";
    else if (dodgeT > 0) frame = "dodge";
    else if (blockT > 0) frame = "blk";
    else if (hitT > 0.1) frame = "hurt";
    else if (atkP > 0) frame = ranged ? "cast" : "atk";
    else if (runAmt > 0.12) {
      var cyc = ((anim % (Math.PI * 2)) + Math.PI * 2) % (Math.PI * 2);
      frame = "r" + (Math.floor(cyc / (Math.PI * 2) * 8) % 8) +
              (limping ? "L" : "");
    } else {
      /* idle dýchanie v kvantovaných krokoch (rýchlejšie pri zranení) */
      frame = Math.sin(now * (2.3 + hurt * 2.4) + bob) > 0.25 ? "i1" : "i0";
    }
    var pose = poseFor(frame);
    var sprite = getSprite(cls, color, tier, frame, flash, dmg);
    var pal = makePalette(cls, color, tier, flash);

    /* posuny a náklony, všetko kvantované na pixelové kroky */
    var bobY = Math.round(Math.abs(Math.sin(anim)) * 1.3 * runAmt) * px;
    if (limping) bobY += Math.round(Math.max(0, Math.sin(anim)) * 1.4 *
                                    runAmt) * px;
    var floatY = cls === "ghost"
      ? Math.round(Math.sin(now * 2.6 + bob) * 1.6) * px + px * 1.5 : 0;
    var shake = 0;
    if (hitT > 0) shake += Math.round(Math.sin(now * 85 + bob) * 2 *
                                      (hitT / 0.3)) * px * 0.8;
    if (fearT > 0) shake += Math.round(Math.sin(now * 46 + bob) * 1.4) *
                            px * 0.7;
    var lean = runAmt * 0.09 + atkEase * (ranged ? 0.07 : 0.20) -
               (hitT > 0 ? 0.17 * (hitT / 0.3) : 0) + hurt * 0.07 -
               (dodgeT > 0 ? 0.30 * clamp(dodgeT / 0.34, 0, 1) : 0) +
               (limping ? Math.sin(anim) * 0.045 * runAmt : 0);
    lean = q(lean, 0.035);
    var fallEase = fallT > 0 ? 1 - Math.pow(1 - clamp(fallT, 0, 1), 3) : 0;
    var fallRot = fallT > 0 ? q(-fallEase * 1.45, 0.14) : 0;
    var spawnScale = spawn >= 1 ? 1
      : q(clamp(1 + 2.2 * Math.pow(spawn - 1, 3) +
                1.2 * Math.pow(spawn - 1, 2) * spawn, 0.05, 1.12), 1 / 16);
    var lunge = atkEase * (ranged ? 1.6 : 4.2);   // v sprite pixeloch

    ctx.save();
    ctx.imageSmoothingEnabled = false;

    /* pixelový tieň pod postavou (riadky blokov = elipsa) */
    ctx.save();
    ctx.globalAlpha = baseAlpha * (cls === "ghost" ? 0.20 : 0.38) *
                      (0.35 + 0.65 * fallAlpha);
    ctx.fillStyle = "#05070d";
    var shW = size * (cls === "ghost" ? 0.62 : 0.82) * spawnScale;
    var shRows = [0.62, 0.92, 1, 0.92, 0.62];
    for (var sr = 0; sr < shRows.length; sr++) {
      var rw = shW * shRows[sr];
      ctx.fillRect(f.x + size * 0.10 - rw / 2,
                   f.y + px * (0.4 + sr * 0.85), rw, px * 0.9);
    }
    ctx.restore();

    /* spawn: pixelový kruh štvorčekov okolo nôh */
    if (spawn < 1) {
      ctx.save();
      ctx.globalAlpha = baseAlpha * 0.8;
      ctx.fillStyle = gold ? "#f6c453" : color;
      for (var si = 0; si < 10; si++) {
        var sa = si / 10 * Math.PI * 2 + now * 3;
        var srad = size * (1.15 - spawn * 0.55);
        var ss = Math.max(2, px * 1.6);
        ctx.fillRect(Math.round(f.x + Math.cos(sa) * srad) - ss / 2,
                     Math.round(f.y - size * 0.5 +
                                Math.sin(sa) * srad * 0.45) - ss / 2, ss, ss);
      }
      ctx.restore();
    }

    /* úskok: afterimage siluety proti smeru pohybu */
    if (dodgeT > 0 && fallT <= 0) {
      var dDir = (f.vx || 0) !== 0 ? Math.sign(f.vx) : face;
      for (var ai = 2; ai >= 1; ai--) {
        ctx.save();
        ctx.globalAlpha = baseAlpha * (ai === 1 ? 0.24 : 0.11);
        ctx.translate(f.x - dDir * size * 0.34 * ai, f.y - bobY);
        ctx.scale(face * spawnScale * px, spawnScale * px);
        ctx.rotate(lean);
        ctx.drawImage(sprite, -CX - sprite._ox, -SH - sprite._oy);
        ctx.restore();
      }
    }

    /* ---------------- hlavná postava (súradnice = sprite pixely) */
    ctx.save();
    ctx.globalAlpha = baseAlpha;
    ctx.translate(f.x + shake, f.y - bobY - floatY);
    ctx.scale(face * spawnScale * px, spawnScale * px);
    ctx.rotate(lean + fallRot);
    ctx.translate(lunge, fallEase * 3);
    ctx.translate(-CX, -SH);   // ďalej kreslíme v sprite súradniciach

    if (cls === "ghost") ctx.globalAlpha = baseAlpha * 0.92;
    ctx.drawImage(sprite, -sprite._ox, -sprite._oy);
    ctx.globalAlpha = baseAlpha;
    /* svietiace oči: jemná žiara okolo pixelových očí */
    if (!flash && fallT <= 0) {
      var eyeY = { knight: 9, ninja: 9, mage: 11, robot: 8,
                   archer: 10, viking: 10, pirate: 11, ghost: 9 }[cls] || 9;
      var pulse = 0.55 + 0.30 * Math.sin(now * 5 + bob);
      ctx.save();
      ctx.globalAlpha = baseAlpha * pulse;
      ctx.fillStyle = pal.E;
      var eyeXs = cls === "pirate" ? [18.5] : [13.5, 18.5];
      for (var ei = 0; ei < eyeXs.length; ei++) {
        ctx.fillRect(eyeXs[ei] - 1.6, eyeY + pose.dy - 1.6, 3.2, 3.2);
        ctx.globalAlpha = baseAlpha * pulse * 0.35;
        ctx.fillRect(eyeXs[ei] - 2.8, eyeY + pose.dy - 2.8, 5.6, 5.6);
        ctx.globalAlpha = baseAlpha * pulse;
      }
      ctx.restore();
    }

    /* štít rytiera na zadnej ruke (mimo bloku), pred trupom ako
       v návrhu, aby bol červený kríž jasne viditeľný */
    if (cls === "knight" && blockT <= 0) {
      var shBack = getShield(color, tier, flash);
      ctx.save();
      ctx.translate(pose.backHand[0] - 2, pose.backHand[1] + pose.dy + 1);
      ctx.rotate(0.08);
      ctx.drawImage(shBack, -shBack._ax, -shBack._ay);
      ctx.restore();
    }

    /* ----- predná ruka + zbraň ----- */
    var hand, wang;
    var sway = Math.sin(now * 2.4 + bob) * 0.06;
    if (cls === "mage")        { hand = [23, 25]; wang = -1.35 + sway; }
    else if (cls === "archer") { hand = [24, 22]; wang = -0.12; }
    else if (cls === "robot")  { hand = [24, 23]; wang = -0.06; }
    else if (cls === "ninja")  { hand = [22, 26]; wang = 0.85; }
    else if (cls === "ghost")  { hand = [23, 24]; wang = -1.35 + sway; }
    else if (cls === "viking") { hand = [23, 25]; wang = -0.65 + sway; }
    else                       { hand = [23, 25]; wang = -0.95 + sway; }
    if (runAmt > 0.12 && atkP <= 0 && blockT <= 0) {
      hand = [hand[0] - Math.sin(anim) * 2.4 * runAmt,
              hand[1] - Math.abs(Math.cos(anim)) * 1.2 * runAmt];
    }
    if (blockT > 0) {
      hand = [24, 20];
      wang = cls === "archer" ? 0 : (cls === "robot" ? -0.85 : -1.45);
    } else if (atkP > 0 && !ranged) {
      /* melee švih: náprah, rýchly sek, návrat; slashDir strieda smer */
      var wind = clamp(atkP / 0.30, 0, 1);
      var slash = clamp((atkP - 0.30) / 0.45, 0, 1);
      var se = 1 - Math.pow(1 - slash, 3);
      var rec = clamp((atkP - 0.78) / 0.22, 0, 1);
      var idleAng = -0.95;
      var startAng = (f.slashDir < 0) ? 0.95 : -2.05;
      var endAng = (f.slashDir < 0) ? -1.95 : 0.85;
      wang = lerp(idleAng, startAng, wind * (1 - slash));
      wang = lerp(wang, endAng, se);
      wang = lerp(wang, idleAng, rec * rec);
      hand = [23 + atkEase * 3.4,
              24 - atkEase * (f.slashDir < 0 ? -1.6 : 2.2)];
    } else if (atkP > 0 && ranged) {
      /* ranged: žiadne mávanie zbraňou, len zamierenie / zdvihnutie */
      if (cls === "mage") {
        wang = lerp(-1.35, -1.80, atkEase);
        hand = [23 + atkEase * 2, 25 - atkEase * 4.5];
      } else if (cls === "archer") {
        wang = lerp(-0.12, 0, atkEase);
        hand = [25, 21];
      } else if (cls === "robot") {
        var recoil = (atkP > 0.30 && atkP < 0.58)
          ? Math.sin((atkP - 0.30) / 0.28 * Math.PI) : 0;
        wang = -0.06 + recoil * 0.20;
        hand = [24 - recoil * 2.6, 23 - recoil * 0.8];
      } else if (cls === "ninja") {
        /* hod shurikenu: ruka švihne dopredu, katana ostáva vzadu */
        hand = [21 + atkEase * 6, 23 - atkEase * 2];
        wang = 0.85;
      } else if (cls === "ghost") {
        wang = lerp(-1.35, -1.70, atkEase);
        hand = [23 + atkEase * 1.5, 24 - atkEase * 4];
      }
    }
    if (hitT > 0) { wang += 0.45 * (hitT / 0.3); hand[1] += 2 * (hitT / 0.3); }
    if (dodgeT > 0) { wang -= 0.5; hand[0] -= 2; }
    if (fallT > 0) { wang += 0.85 * fallEase; hand[1] += 3 * fallEase; }
    hand[1] += pose.dy;

    var lcNear = limbColors(cls, pal, false);
    var shNear = [22, 20 + pose.dy];
    var elbow = [(shNear[0] + hand[0]) / 2 + 0.5,
                 (shNear[1] + hand[1]) / 2 + 2.2];
    limb(ctx, shNear[0], shNear[1], elbow[0], elbow[1], 4.4,
         lcNear[3], lightenHex(lcNear[3]), null, pal);
    limb(ctx, elbow[0], elbow[1], hand[0], hand[1], 3.6,
         cls === "robot" ? pal.G : (cls === "ghost" ? pal.W : pal.S),
         pal.W === pal.S ? pal.S : lightenHex(
           cls === "robot" ? pal.G : (cls === "ghost" ? pal.W : pal.S)),
         null, pal);

    var weapon = getWeapon(cls, color, tier, flash);
    ctx.save();
    ctx.translate(hand[0], hand[1]);
    ctx.rotate(q(wang, Math.PI / 36));          // uhol v 5° krokoch
    ctx.drawImage(weapon, -weapon._ax, -weapon._ay);
    ctx.restore();

    /* ruka cez úchop zbrane */
    ctx.fillStyle = pal.K;
    ctx.fillRect(hand[0] - 2.2, hand[1] - 2.2, 4.4, 4.4);
    ctx.fillStyle = cls === "robot" ? pal.G
                  : (cls === "ghost" ? pal.W : pal.S);
    ctx.fillRect(hand[0] - 1.6, hand[1] - 1.6, 3.2, 3.2);

    /* šíp v luku počas napínania (po výstrele zmizne) */
    if (cls === "archer" && atkP > 0 && atkP < 0.55 && blockT <= 0) {
      var pull = atkP < 0.30 ? atkP / 0.30 : 1 - (atkP - 0.30) / 0.25;
      drawArrow(ctx, hand[0] - 2 - pull * 3.5, hand[1], pal);
    }

    /* pixelový oblúk seknutia (len melee) */
    if (!ranged && atkP > 0.30 && atkP < 0.95 && blockT <= 0) {
      var sp = (atkP - 0.30) / 0.65;
      var trail = (f.slashDir < 0) ? [wang - 0.08, wang + 0.9]
                                   : [wang - 0.9, wang + 0.08];
      pixelArc(ctx, hand[0], hand[1], 16.5, trail[0], trail[1], 3.0,
               gold ? "#ffe9a8" : pal.V, 0.80 * (1 - sp));
    }

    /* blok: štít vpredu (rytier) + pixelový oblúk bloku */
    if (blockT > 0) {
      if (cls === "knight") {
        var shFront = getShield(color, tier, flash);
        ctx.save();
        ctx.translate(25, 24 + pose.dy);
        ctx.rotate(-0.06);
        ctx.drawImage(shFront, -shFront._ax, -shFront._ay);
        ctx.restore();
      }
      var ba = clamp(blockT / 0.42, 0, 1);
      pixelArc(ctx, 16, 25 + pose.dy, 18, -1.18, 1.18, 2.6,
               gold ? "#f6c453" : "#fde68a", 0.80 * ba);
      pixelArc(ctx, 16, 25 + pose.dy, 15.5, -1.05, 1.05, 1.6,
               "#ffffff", 0.45 * ba);
    }

    /* ranged žiara: kryštál / kosa / ústie blastera / hod */
    if (atkP > 0 && ranged && blockT <= 0) {
      var tip = null, glowCol = "#c084fc";
      if (cls === "mage")  { tip = [24, -1]; glowCol =
        Math.floor(now * 8) % 2 ? "#b26bff" : "#4fe3f2"; }
      if (cls === "ghost") { tip = [20, -5]; glowCol = "#63e6ff"; }
      if (cls === "robot" && atkP > 0.28 && atkP < 0.50) {
        tip = [19, -1]; glowCol = "#fde68a";
      }
      if (tip) {
        var ca = Math.cos(wang), sa2 = Math.sin(wang);
        var tx = hand[0] + tip[0] * ca - tip[1] * sa2;
        var ty = hand[1] + tip[0] * sa2 + tip[1] * ca;
        pixelStar(ctx, tx, ty, 3 + atkEase * 3.5, glowCol,
                  0.55 + atkEase * 0.45);
      }
      if (cls === "ninja" && atkP < 0.42) {
        pixelStar(ctx, hand[0] + 3, hand[1] - 1, 2.6, "#eef1f5", 0.8);
      }
    }

    /* zásah: pixelová hviezda na hrudi */
    if (hitT > 0.16) {
      pixelStar(ctx, 19, 23 + pose.dy, 2.5 + (0.3 - hitT) * 22,
                "#ffffff", clamp(hitT / 0.3, 0, 1) * 0.9);
    }

    /* strach: kvapky potu */
    if (fearT > 0) {
      ctx.save();
      ctx.fillStyle = "#67e8f9";
      var ft1 = (now * 1.7 + bob) % 1, ft2 = (now * 1.7 + bob + 0.5) % 1;
      ctx.fillRect(22, 6 + ft1 * 9, 1.8, 2.6);
      ctx.fillRect(7, 8 + ft2 * 9, 1.8, 2.6);
      ctx.restore();
    }

    /* zlaté brnenie podľa tieru: trblietanie, od tieru 2 aura
       pri nohách, tier 3 najvýraznejší (ale nie neporaziteľný) */
    if (gold && fallT <= 0) {
      if (tier >= 2) {
        ctx.save();
        ctx.globalAlpha = baseAlpha * (tier >= 3 ? 0.30 : 0.18) *
          (0.8 + 0.2 * Math.sin(now * 4 + bob));
        ctx.fillStyle = "#f6c453";
        ctx.fillRect(7, 43.4, 18, 1.6);
        ctx.fillRect(10, 45, 12, 1.2);
        ctx.restore();
      }
      var sparkPos = [[10, 5], [22, 18], [12, 26], [20, 10]];
      var sparkIdx = Math.floor(now * 2.6 + bob * 3) % 4;
      var sparkRate = tier >= 3 ? 2 : 3;
      if (Math.floor(now * 5.2 + bob * 3) % sparkRate === 0) {
        var sp2 = sparkPos[sparkIdx];
        pixelStar(ctx, sp2[0], sp2[1] + pose.dy,
                  tier >= 3 ? 3.2 : 2.6, "#ffe9a8", 0.9);
      }
    }

    ctx.restore();   // hlavná postava
    ctx.restore();   // vonkajší save
  }

  var root = typeof window !== "undefined" ? window : globalThis;
  root.N1GHTSprites = { draw: draw, CLASSES: CLASSES.slice(),
                        tierOf: tierOf };
})();
