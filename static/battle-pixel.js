/*
 * N1GHT pixel pipeline pre giveaway battle (1280x720).
 * Temný pixel štýl V2: tmavá zrnitosť, vineta a jemný rim
 * svetla na okraji arény podľa témy (gladiator/night/winter/lava).
 *
 * Svet areny sa kresli do offscreen canvasu 427x240 (PIX = 3) a potom sa
 * ostro (nearest-neighbour) roztiahne na 1280x720. HUD/text kresli volajuci
 * dalej priamo na hlavny canvas, takze zostava ostry.
 *
 * Pouzitie:
 *   var pctx = window.N1GHTPixel.begin();
 *   if (pctx) {
 *     // tu si volajuci aplikuje kameru a kresli svet v 1280x720 suradniciach
 *     drawWorld(pctx);
 *     window.N1GHTPixel.overlay(pctx, arenaName, now, 1, bounds);
 *     window.N1GHTPixel.end(mainCtx, alpha);
 *   }
 */
(function () {
  "use strict";

  var PIX = 3;
  var PW = 427; // ceil(1280 / 3)
  var PH = 240; // 720 / 3
  var WORLD_W = 1280;
  var WORLD_H = 720;

  var DEFAULT_BOUNDS = { cx: 640, cy: 422, rx: 572, ry: 243 };
  var PATTERN_SIZE = 32;

  // Jemne farby textury podla areny. Alfa je uz zapocitana vo farbach,
  // overlay() ju este nasobi parametrom alpha, takze textura nikdy
  // nezakryje postavicky.
  var ARENAS = {
    gladiator: {
      seed: 0x9e3779b9,
      light: "rgba(255,214,150,0.10)",
      dark: "rgba(24,14,6,0.16)",
      mid: "rgba(160,110,58,0.09)",
      crack: "rgba(16,9,4,0.14)",
      scan: "rgba(10,6,3,0.055)",
      rim: "rgba(255,170,80,0.20)",
      vignette: "rgba(8,4,2,0.34)"
    },
    night: {
      seed: 0x85ebca6b,
      light: "rgba(170,200,255,0.09)",
      dark: "rgba(3,6,22,0.18)",
      mid: "rgba(70,95,180,0.08)",
      crack: "rgba(2,4,16,0.15)",
      scan: "rgba(2,4,14,0.06)",
      rim: "rgba(120,170,255,0.22)",
      vignette: "rgba(2,3,12,0.38)"
    },
    winter: {
      seed: 0xc2b2ae35,
      light: "rgba(255,255,255,0.13)",
      dark: "rgba(38,62,92,0.15)",
      mid: "rgba(150,190,230,0.09)",
      crack: "rgba(30,55,85,0.12)",
      scan: "rgba(20,40,66,0.05)",
      rim: "rgba(170,220,255,0.24)",
      vignette: "rgba(8,18,34,0.34)"
    },
    lava: {
      seed: 0x27d4eb2f,
      light: "rgba(255,170,70,0.11)",
      dark: "rgba(20,5,2,0.18)",
      mid: "rgba(230,84,26,0.09)",
      crack: "rgba(10,2,1,0.16)",
      scan: "rgba(12,3,1,0.06)",
      rim: "rgba(255,120,40,0.24)",
      vignette: "rgba(10,2,1,0.38)"
    }
  };

  var canvas = null;
  var ctx = null;
  var createFailed = false;
  var patternCache = {}; // arena -> { canvas, pattern, patternCtx }

  function clampAlpha(alpha) {
    if (alpha === undefined || alpha === null) return 1;
    var a = Number(alpha);
    if (!isFinite(a)) return 1;
    if (a < 0) return 0;
    if (a > 1) return 1;
    return a;
  }

  function arenaKey(arenaName) {
    var name = String(arenaName == null ? "" : arenaName).toLowerCase();
    if (name.indexOf("lava") !== -1) return "lava";
    if (
      name.indexOf("winter") !== -1 ||
      name.indexOf("snow") !== -1 ||
      name.indexOf("zim") !== -1
    ) {
      return "winter";
    }
    if (name.indexOf("night") !== -1 || name.indexOf("noc") !== -1) {
      return "night";
    }
    return "gladiator";
  }

  function ensureCanvas() {
    if (canvas && ctx) return true;
    if (createFailed) return false;
    try {
      if (typeof document === "undefined" || !document.createElement) {
        createFailed = true;
        return false;
      }
      var c = document.createElement("canvas");
      if (!c || typeof c.getContext !== "function") {
        createFailed = true;
        return false;
      }
      c.width = PW;
      c.height = PH;
      var g = c.getContext("2d");
      if (!g) {
        createFailed = true;
        return false;
      }
      canvas = c;
      ctx = g;
      return true;
    } catch (err) {
      canvas = null;
      ctx = null;
      createFailed = true;
      return false;
    }
  }

  /*
   * Vycisti offscreen canvas a nastavi transform svet (1280x720) ->
   * pixely (427x240). Vracia 2D ctx, alebo null, ak sa canvas nepodarilo
   * vytvorit (volajuci vtedy kresli priamo na hlavny canvas).
   */
  function begin() {
    if (!ensureCanvas()) return null;
    try {
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      ctx.globalAlpha = 1;
      ctx.globalCompositeOperation = "source-over";
      ctx.imageSmoothingEnabled = false;
      if ("shadowBlur" in ctx) ctx.shadowBlur = 0;
      if ("filter" in ctx) ctx.filter = "none";
      ctx.clearRect(0, 0, PW, PH);
      ctx.setTransform(PW / WORLD_W, 0, 0, PH / WORLD_H, 0, 0);
      return ctx;
    } catch (err) {
      return null;
    }
  }

  /*
   * Nakresli offscreen canvas na hlavny canvas na plochu 0,0,1280,720.
   * Predpoklada, ze mainCtx ma uz aplikovany fit transform do priestoru
   * 1280x720. Po nakresleni obnovi globalAlpha na 1.
   */
  function end(mainCtx, alpha) {
    if (!mainCtx || !canvas || typeof mainCtx.drawImage !== "function") {
      return false;
    }
    try {
      mainCtx.imageSmoothingEnabled = false;
      mainCtx.globalAlpha = clampAlpha(alpha);
      mainCtx.drawImage(canvas, 0, 0, WORLD_W, WORLD_H);
      return true;
    } catch (err) {
      return false;
    } finally {
      try {
        mainCtx.globalAlpha = 1;
      } catch (err) {
        /* nic */
      }
    }
  }

  // Deterministicky generator, aby vzor medzi snimkami neblikalo.
  function makeRng(seed) {
    var state = seed >>> 0;
    return function () {
      state = (state + 0x6d2b79f5) >>> 0;
      var t = state;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function makePatternCanvas(palette) {
    var c = document.createElement("canvas");
    if (!c || typeof c.getContext !== "function") return null;
    c.width = PATTERN_SIZE;
    c.height = PATTERN_SIZE;
    var g = c.getContext("2d");
    if (!g) return null;

    var rand = makeRng(palette.seed);
    var x;
    var y;
    var r;

    // Riedke zrnka piesku / kamena / snehu / popola: vacsina dlazdice
    // zostava priehladna.
    for (y = 0; y < PATTERN_SIZE; y++) {
      for (x = 0; x < PATTERN_SIZE; x++) {
        r = rand();
        if (r < 0.07) {
          g.fillStyle = palette.light;
        } else if (r < 0.13) {
          g.fillStyle = palette.dark;
        } else if (r < 0.17) {
          g.fillStyle = palette.mid;
        } else {
          continue;
        }
        g.fillRect(x, y, 1, 1);
      }
    }

    // Par kratkych vodorovnych prasklin / spar medzi kamenmi.
    g.fillStyle = palette.crack;
    for (var i = 0; i < 6; i++) {
      x = Math.floor(rand() * (PATTERN_SIZE - 4));
      y = Math.floor(rand() * PATTERN_SIZE);
      g.fillRect(x, y, 2 + Math.floor(rand() * 3), 1);
    }

    return c;
  }

  function getPattern(targetCtx, key, palette) {
    var entry = patternCache[key];
    if (!entry) {
      entry = { canvas: null, pattern: null, patternCtx: null, failed: false };
      patternCache[key] = entry;
      try {
        entry.canvas = makePatternCanvas(palette);
      } catch (err) {
        entry.canvas = null;
      }
      if (!entry.canvas) entry.failed = true;
    }
    if (entry.failed || !entry.canvas) return null;
    if (entry.pattern && entry.patternCtx === targetCtx) return entry.pattern;
    if (typeof targetCtx.createPattern !== "function") return null;

    try {
      var pattern = targetCtx.createPattern(entry.canvas, "repeat");
      if (!pattern) return null;
      // Jeden pixel vzoru ma byt jeden pixel offscreen canvasu, t. j.
      // PIX svetovych jednotiek (kresli sa vo svetovych suradniciach).
      if (typeof pattern.setTransform === "function") {
        try {
          pattern.setTransform({ a: PIX, b: 0, c: 0, d: PIX, e: 0, f: 0 });
        } catch (err) {
          /* starsi prehliadac: vzor bude jemnejsi, ale funkcny */
        }
      }
      entry.pattern = pattern;
      entry.patternCtx = targetCtx;
      return pattern;
    } catch (err) {
      return null;
    }
  }

  // Zalozna cesta, ak createPattern nie je k dispozicii: riedke bodky
  // priamo vo svetovych suradniciach, len vnutri elipsy areny.
  function drawFallbackDots(targetCtx, palette, bounds) {
    var step = PIX * 5;
    var rand = makeRng(palette.seed);
    var colors = [palette.light, palette.dark, palette.mid];
    for (var y = bounds.cy - bounds.ry; y < bounds.cy + bounds.ry; y += step) {
      for (var x = bounds.cx - bounds.rx; x < bounds.cx + bounds.rx; x += step) {
        var r = rand();
        if (r >= 0.45) continue;
        var dx = (x - bounds.cx) / bounds.rx;
        var dy = (y - bounds.cy) / bounds.ry;
        if (dx * dx + dy * dy > 1) continue;
        targetCtx.fillStyle = colors[Math.floor(rand() * colors.length)];
        targetCtx.fillRect(x, y, PIX, PIX);
      }
    }
  }

  function normalizeBounds(bounds) {
    var b = {
      cx: DEFAULT_BOUNDS.cx,
      cy: DEFAULT_BOUNDS.cy,
      rx: DEFAULT_BOUNDS.rx,
      ry: DEFAULT_BOUNDS.ry
    };
    if (bounds && typeof bounds === "object") {
      if (isFinite(bounds.cx)) b.cx = Number(bounds.cx);
      if (isFinite(bounds.cy)) b.cy = Number(bounds.cy);
      if (isFinite(bounds.rx) && Number(bounds.rx) > 0) b.rx = Number(bounds.rx);
      if (isFinite(bounds.ry) && Number(bounds.ry) > 0) b.ry = Number(bounds.ry);
    }
    return b;
  }

  function pulse(key, now) {
    var t = isFinite(now) ? Number(now) : 0;
    if (key === "lava") return 0.92 + 0.08 * Math.sin(t / 700);
    if (key === "winter") return 0.95 + 0.05 * Math.sin(t / 1100 + 1.3);
    if (key === "night") return 0.97 + 0.03 * Math.sin(t / 1400);
    return 1;
  }

  /*
   * Jemna pixel textura nad svetom. Vola sa pred end(), kresli vo
   * svetovych suradniciach (aktualny transform ctx sa respektuje, takze
   * funguje aj s aplikovanou kamerou) a len vnutri elipsy areny, aby
   * mimo nej zostala priehladnost zachovana.
   *
   * overlay(ctx, arenaName, now, alpha, bounds)
   *   bounds = { cx, cy, rx, ry } (volitelne)
   */
  function overlay(targetCtx, arenaName, now, alpha, bounds) {
    if (!targetCtx || typeof targetCtx.fillRect !== "function") return false;
    var a = clampAlpha(alpha);
    if (a <= 0) return false;

    var key = arenaKey(arenaName);
    var palette = ARENAS[key];
    var b = normalizeBounds(bounds);
    var prevAlpha = targetCtx.globalAlpha;

    try {
      if (typeof targetCtx.save === "function") targetCtx.save();

      // Clip na elipsu areny.
      if (typeof targetCtx.beginPath === "function") targetCtx.beginPath();
      if (typeof targetCtx.ellipse === "function") {
        targetCtx.ellipse(b.cx, b.cy, b.rx, b.ry, 0, 0, Math.PI * 2);
      } else if (typeof targetCtx.rect === "function") {
        targetCtx.rect(b.cx - b.rx, b.cy - b.ry, b.rx * 2, b.ry * 2);
      }
      if (typeof targetCtx.clip === "function") targetCtx.clip();

      targetCtx.globalAlpha = a * pulse(key, now);

      var pattern = null;
      try {
        pattern = getPattern(targetCtx, key, palette);
      } catch (err) {
        pattern = null;
      }

      if (pattern) {
        targetCtx.fillStyle = pattern;
        targetCtx.fillRect(b.cx - b.rx, b.cy - b.ry, b.rx * 2, b.ry * 2);
      } else {
        drawFallbackDots(targetCtx, palette, b);
      }

      // Naznak scanlines: 1 pixel (PIX svetovych jednotiek) kazde 4 pixely.
      targetCtx.fillStyle = palette.scan;
      var lineStep = PIX * 4;
      var startY = b.cy - b.ry;
      for (var y = startY; y < b.cy + b.ry; y += lineStep) {
        targetCtx.fillRect(b.cx - b.rx, y, b.rx * 2, PIX);
      }

      // Temna vineta k okrajom areny (stale len vnutri elipsy,
      // mimo nej zostava priehladnost) + jemny rim svetla hore.
      if (typeof targetCtx.createRadialGradient === "function") {
        var vg = targetCtx.createRadialGradient(
          b.cx, b.cy, Math.min(b.rx, b.ry) * 0.55,
          b.cx, b.cy, b.rx * 1.02);
        vg.addColorStop(0, "rgba(0,0,0,0)");
        vg.addColorStop(1, palette.vignette);
        targetCtx.fillStyle = vg;
        targetCtx.fillRect(b.cx - b.rx, b.cy - b.ry, b.rx * 2, b.ry * 2);
      }
      if (typeof targetCtx.beginPath === "function" &&
          typeof targetCtx.ellipse === "function" &&
          typeof targetCtx.stroke === "function") {
        targetCtx.strokeStyle = palette.rim;
        targetCtx.lineWidth = PIX;
        targetCtx.beginPath();
        targetCtx.ellipse(b.cx, b.cy, b.rx - PIX, b.ry - PIX,
                          0, Math.PI * 1.08, Math.PI * 1.92);
        targetCtx.stroke();
      }

      return true;
    } catch (err) {
      return false;
    } finally {
      try {
        if (typeof targetCtx.restore === "function") targetCtx.restore();
      } catch (err) {
        /* nic */
      }
      try {
        targetCtx.globalAlpha =
          prevAlpha === undefined || prevAlpha === null ? 1 : prevAlpha;
      } catch (err) {
        /* nic */
      }
    }
  }

  var root =
    typeof window !== "undefined"
      ? window
      : typeof globalThis !== "undefined"
        ? globalThis
        : {};

  root.N1GHTPixel = {
    PIX: PIX,
    PW: PW,
    PH: PH,
    begin: begin,
    end: end,
    overlay: overlay,
    arenaKey: arenaKey
  };
})();
