"""Página: caderno de observação noturna, acento turquesa, pegadas."""

PAGINA = """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 190 · Animais &amp; Natureza</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;color:#e8fbff;background:radial-gradient(800px 460px at 88% -8%,#0b3d4a,transparent),radial-gradient(700px 500px at -10% 110%,#06303a,transparent),#04141a;min-height:100vh}
.wrap{max-width:1180px;margin:0 auto;padding:34px 22px 60px;position:relative}
.eyebrow{color:#2dd4bf;font-weight:800;letter-spacing:.18em;font-size:13px}
h1{font-size:50px;margin:6px 0 4px}.sub{color:#8fc7cf;font-size:18px;margin:0 0 20px}
.lua{position:absolute;top:26px;right:34px;width:74px;height:74px;border-radius:50%;background:#f4fbff;box-shadow:-22px 6px 0 0 #04141a inset,0 0 44px #2dd4bf66}
.pills{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:22px}
.pill{border:1px solid #14655e;background:rgba(8,42,48,.55);color:#b9f2e9;padding:9px 18px;border-radius:999px;font-weight:700;cursor:pointer}
.pill.on{background:#2dd4bf;color:#03302a;border-color:#2dd4bf}
.card{background:rgba(8,38,46,.58);border:1px solid rgba(45,212,191,.28);border-radius:26px;padding:24px;backdrop-filter:blur(10px);margin-top:20px}
.rotulo{color:#8fc7cf;font-weight:700;letter-spacing:.08em;text-transform:uppercase;font-size:13px}
.big{font-size:88px;font-weight:900;line-height:1;color:#2dd4bf}
.nums{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px;margin-top:16px}
.num{background:rgba(4,26,32,.75);border-radius:20px;padding:16px}.num b{font-size:30px;display:block}
.trilha{display:flex;justify-content:space-between;padding:6px 10px 0;color:#2dd4bf;font-size:26px;letter-spacing:8px}
.trilha span:nth-child(even){transform:translateY(14px) rotate(18deg);display:inline-block}
.linha{display:grid;grid-template-columns:86px 1fr auto;gap:14px;padding:14px 6px;border-bottom:1px dashed rgba(143,199,207,.35);align-items:center}
.linha .hora{font-weight:900;color:#2dd4bf;font-size:20px}
.linha small{color:#8fc7cf;display:block}
textarea{width:100%;min-height:150px;background:#051e26;color:#dcf7f4;border:1px solid #14655e;border-radius:16px;padding:14px;font-family:ui-monospace,monospace}
button.acao{background:#2dd4bf;color:#03302a;border:0;padding:13px 24px;border-radius:999px;font-weight:900;cursor:pointer;font-size:16px}
pre{white-space:pre-wrap;background:#051e26;border-radius:16px;padding:16px;color:#b9f2e9}
</style></head><body><div class="wrap"><div class="lua"></div>
<div class="eyebrow">ARA 190 · FUNDAMENTOS &amp; APRENDIZADO</div>
<h1>Animais &amp; Natureza</h1>
<p class="sub">Comportamento animal e observação respeitosa — caderno de campo noturno, sem sair da sua máquina.</p>
<nav class="pills"><button class="pill on" onclick="demo()">Sessão do entardecer</button><button class="pill" onclick="document.getElementById('entrada').focus()">Registrar observação</button></nav>
<div class="trilha" aria-hidden="true"><span>🐾</span><span>🐾</span><span>🐾</span><span>🐾</span><span>🐾</span><span>🐾</span><span>🐾</span><span>🐾</span></div>
<section class="card"><div class="rotulo">Espécies na sessão</div>
<div class="big" id="especies">—</div>
<div class="nums">
<div class="num"><span class="rotulo">Observações</span><b id="obs">—</b></div>
<div class="num"><span class="rotulo">Tempo de campo</span><b id="tempo">—</b></div>
<div class="num"><span class="rotulo">Diversidade (Shannon)</span><b id="shannon">—</b></div>
<div class="num"><span class="rotulo">Mais vista</span><b id="mais">—</b></div>
</div>
<div id="linhas" style="margin-top:14px"></div></section>
<section class="card"><h2>Registrar observações (JSON)</h2>
<textarea id="entrada"></textarea>
<p><button class="acao" onclick="analisar()">Analisar sessão</button></p>
<pre id="saida">Carregando a sessão fictícia…</pre></section>
</div>
<script>
function mostra(r){
 document.getElementById('especies').textContent=r.especies;
 document.getElementById('obs').textContent=r.observacoes;
 document.getElementById('tempo').textContent=String(r.tempo_total_min).replace('.',',')+' min';
 document.getElementById('shannon').textContent=String(r.diversidade_shannon).replace('.',',');
 document.getElementById('mais').textContent=r.especie_mais_vista;
 var box=document.getElementById('linhas'); box.innerHTML='';
 r.linhas.forEach(function(l){
  var d=document.createElement('div'); d.className='linha';
  d.innerHTML='<div class="hora">'+l.horario+'</div><div><b>'+l.especie+'</b> · '+l.comportamento+'<small>'+l.leitura_comportamento+'</small></div><div>'+(l.etica_ok?'✓ respeitoso':'⚠ perto demais')+'<small>'+l.nota_etica+'</small></div>';
  box.appendChild(d);});
 document.getElementById('saida').textContent='Alertas:\n- '+r.alertas.join('\n- ')+'\n\nDicas:\n- '+r.dicas.join('\n- ');
}
function demo(){fetch('/api/demo').then(function(r){return r.json()}).then(function(j){
 document.getElementById('entrada').value=JSON.stringify(j.entrada,null,2); mostra(j.resumo);});}
function analisar(){fetch('/api/analisar',{method:'POST',headers:{'Content-Type':'application/json'},body:document.getElementById('entrada').value})
 .then(function(r){return r.json()}).then(function(j){
  if(j.erro){document.getElementById('saida').textContent='Erro: '+j.erro;return;} mostra(j);});}
demo();
</script></body></html>
"""
