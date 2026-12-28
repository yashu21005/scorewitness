"""Make one self-contained page for sharing."""
h, e, d = (open("app/" + f).read() for f in ("index.html", "engine.js", "demo.json"))
h = h.replace('<script src="engine.js"></script>', "<script>" + e + "</script>").replace("fetch('demo.json').then(r=>r.json())", "Promise.resolve(" + d + ")")
assert "fetch(" not in h; open("scorewitness-demo.html", "w").write(h)
