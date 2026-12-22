"""Converte o HTML do artifact Rolê RMC na página do app (PWA + app Android).

Uso: python3 tools/sync.py <arquivo-do-artifact.html> [saida=web/index.html]
Tira o invólucro do visualizador, se houver, e injeta: manifest, ícones, tela de abertura
com a assinatura lobato.tecnologia, service worker e o aviso "Baixe o app".
"""
import re, sys, pathlib

src = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
out = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else "web/index.html")

# 1) tira o invólucro do visualizador (tudo antes do <!DOCTYPE html> da página e depois do </html>)
i = src.find("<!DOCTYPE html>")
if i == -1: i = src.lower().find("<!doctype html>\n<html")
page = src[i:] if i >= 0 else src
j = page.find("</html>")
page = page[: j + len("</html>")] if j >= 0 else page

HEAD = """
<meta name="theme-color" content="#0f0d14">
<meta name="description" content="Shows, bailes, festas, comida e lugares em Campinas e região, atualizado todo dia.">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Rolê RMC">
<style>
  #splash{position:fixed;inset:0;z-index:9999;background:#0f0d14;display:flex;align-items:center;justify-content:center;transition:opacity .5s}
  #splash img{width:min(78vw,380px);height:auto}
  #splash.off{opacity:0;pointer-events:none}
  #getapp{display:none;align-items:center;gap:12px;background:#1a1722;border:1px solid #2e2939;border-radius:16px;padding:12px 14px;margin:8px 0 4px}
  #getapp img{width:44px;height:44px;border-radius:12px}
  #getapp b{display:block;font-size:14px}
  #getapp span{font-size:12px;color:#a59fb3}
  #getapp a{margin-left:auto;background:#ff3d8b;color:#fff;font-weight:800;font-size:13px;text-decoration:none;padding:9px 14px;border-radius:999px;white-space:nowrap}
</style>
"""
BODY_START = """
<div id="splash"><img src="icons/logo-lobato-tecnologia.png" alt="Rolê RMC – criado por lobato.tecnologia"></div>
"""
GETAPP = """
<div id="getapp"><img src="icons/icon-192.png" alt=""><div><b>Baixe o app Rolê RMC</b><span>Android · grátis · atualiza sozinho</span></div>
<a href="https://github.com/Carlinnn-crs/role-rmc/releases/latest/download/RoleRMC.apk">Baixar</a></div>
"""
BODY_END = """
<script>
(function(){
  var inApp = /RoleRMCApp/.test(navigator.userAgent);
  var sp = document.getElementById('splash');
  var seen = false; try { seen = sessionStorage.getItem('splash') === '1'; sessionStorage.setItem('splash','1'); } catch(e){}
  setTimeout(function(){ sp.classList.add('off'); setTimeout(function(){ sp.remove(); }, 600); }, seen ? 0 : 1400);
  if (!inApp && /Android/i.test(navigator.userAgent)) { var g = document.getElementById('getapp'); if (g) g.style.display = 'flex'; }
  if ('serviceWorker' in navigator) { navigator.serviceWorker.register('sw.js').catch(function(){}); }
})();
</script>
"""

page = page.replace("</title>", "</title>" + HEAD, 1)
page = re.sub(r"<body[^>]*>", lambda m: m.group(0) + BODY_START, page, count=1)
page = page.replace("</header>", GETAPP + "</header>", 1)
page = page.replace("</body>", BODY_END + "</body>", 1)

out.write_text(page, encoding="utf-8")
print(f"{out}: {len(page)//1024} KB")
