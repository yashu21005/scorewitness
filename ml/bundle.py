"""Make one self-contained page for sharing."""
h, e, d, q, l = (open("app/" + f).read() for f in ("index.html", "engine.js", "demo.json", "published.json", "library.json"))
h = h.replace('<script src="engine.js"></script>', "<script>" + e + "</script>").replace("Promise.all(['demo.json','published.json','library.json'].map(f=>fetch(f).then(r=>r.json())))", "Promise.resolve([" + d + "," + q + "," + l + "])")
assert "fetch(" not in h; open("scorewitness-demo.html", "w").write(h)
