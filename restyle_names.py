p = "names.html"
t = open(p, encoding="utf-8").read()
i = t.index("<style>") + 7
j = t.index("</style>")
new = '''
*{box-sizing:border-box}
body{margin:0;background:#f4f5f7;font:14px/1.65 "Microsoft YaHei","PingFang SC",sans-serif;color:#222}
main{max-width:1000px;margin:0 auto;padding:22px 14px 60px}
h1{font-size:20px;margin:0 0 6px}
.sub{color:#8b8f96;font-size:13px;margin-bottom:18px}
.bar{display:flex;gap:10px;align-items:center;margin-bottom:16px;flex-wrap:wrap}
.bar button{font:inherit;font-size:13px;padding:5px 12px;border:1px solid #d9dce0;border-radius:8px;background:#fff;cursor:pointer;color:#333}
.bar button:hover{box-shadow:0 2px 8px rgba(0,0,0,.08)}
.bar .sp{color:#c0392b;font-size:12px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(176px,1fr));gap:10px;align-items:start}
.card{background:#fff;border-radius:10px;padding:14px 12px;box-shadow:0 1px 3px rgba(0,0,0,.07);cursor:pointer;user-select:none;min-height:110px}
.card .back{display:none}
.card.open .front{display:none}
.card.open .back{display:block}
.num{font-size:22px;font-weight:600;letter-spacing:1px;color:#222;margin-bottom:8px}
.hint{font-size:12px;color:#a0a4aa}
.bn{font-weight:600;font-size:15px;margin-bottom:8px}
.row{display:flex;justify-content:space-between;gap:8px;font-size:12.5px;padding:2px 0;border-bottom:1px dashed #f0f1f3}
.row span{color:#8b8f96;white-space:nowrap}
.row b{text-align:right;word-break:break-all;font-weight:600}
.top{display:flex;gap:6px;margin-top:8px;flex-wrap:wrap}
.top figure{margin:0;text-align:center;font-size:10px;color:#9aa0a6;width:52px;background:none;box-shadow:none;padding:0}
.top img{height:44px;width:auto;max-width:52px;border-radius:4px;object-fit:contain;display:block}
.top figcaption{margin-top:1px}
@media(max-width:560px){main{padding:16px 10px 50px}.grid{grid-template-columns:repeat(2,1fr);gap:8px}.card{padding:12px 10px;min-height:96px}.num{font-size:20px}.top figure{width:44px}.top img{height:38px;max-width:44px}}
'''
t = t[:i] + new + t[j:]
open(p, "w", encoding="utf-8").write(t)
print("style updated")
