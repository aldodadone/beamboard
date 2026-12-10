#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Testata, menù e piè di pagina del sito dentro BeamBoard.

Si esegue dalla radice del repository beamboard: python3 strumenti/app-chrome.py
"""

from pathlib import Path

R = Path.cwd()
idx = R / "index.html"
t = idx.read_text(encoding="utf-8")

if "sito.css" not in t:
    assert t.count("</head>") == 1
    assert t.count('<script src="js/app.js"></script>') == 1
    t = t.replace("</head>", '<link rel="stylesheet" href="css/sito.css">\n</head>')
    # prima di app.js: testata e piè di pagina esistono già quando l'app misura lo spazio
    t = t.replace('<script src="js/app.js"></script>',
                  '<script src="js/sito.js"></script>\n<script src="js/app.js"></script>')
    idx.write_text(t, encoding="utf-8")

print("fatto")
