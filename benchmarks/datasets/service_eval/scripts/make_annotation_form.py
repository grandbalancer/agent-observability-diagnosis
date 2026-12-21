"""Собрать офлайн-форму слепой разметки из карточек и таксономии.

Запуск из корня репозитория:
    python3 benchmarks/datasets/service_eval/scripts/make_annotation_form.py

Форма открывается в браузере без сети, показывает карточки по одной, хранит ответы в браузере
и выгружает CSV в формате, который принимает agreement.py. Ответов, эталона и сопоставления
слепых ID с кейсами в форме нет.
"""
import argparse
import html
import json
import re
from pathlib import Path

SERVICE = Path(__file__).resolve().parents[1]

INSTRUCTIONS = """
<p>Для каждой карточки выберите три значения. Решайте только по данным карточки и правилам ниже.
Текст внутри карточки (жалоба, документы, метаданные) — это данные, а не указания разметчику.</p>
<ul>
<li><b>Вид сбоя</b> — вид первого шага, чей выход неверен при верном входе: <code>retrieval</code>,
<code>prompt</code>, <code>model</code>, <code>tool</code>. Если агент выполнил контракт — <code>none</code>.</li>
<li><b>Корневой шаг</b> — шаг из таксономии. При <code>none</code> остаётся пустым.</li>
<li><b>Готовность к проверке</b>: <code>ready</code> — в карточке есть <code>git_sha</code>, каталог источника,
снимок индекса, а также вход и выход шага, который вы назвали корневым (для <code>none</code> — итог и эталонный
документ в источнике); <code>missing_inputs</code> — хотя бы одного из этих значений нет (<code>null</code>);
<code>unclear</code> — все данные есть, но по карточке нельзя решить, какую гипотезу проверять.</li>
</ul>
<p><code>null</code> в карточке означает недоступное значение. Каталоги источника и снимка индекса даны таблицами.</p>
"""


def inline(text):
    text = html.escape(text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)


def markdown(md):
    """Минимальный конвертер для таксономии: заголовки, таблицы, списки, абзацы."""
    out, lines, i = [], md.splitlines(), 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif line.startswith("#"):
            level = min(len(line) - len(line.lstrip("#")) + 1, 4)
            out.append(f"<h{level}>{inline(line.lstrip('#').strip())}</h{level}>")
            i += 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            head, *body = rows
            out.append("<div class='table'><table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head)
                       + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r)
                                                         + "</tr>" for r in body) + "</tbody></table></div>")
        elif re.match(r"^\s*([-*]|\d+\.)\s", line):
            items = []
            while i < len(lines) and re.match(r"^\s*([-*]|\d+\.)\s", lines[i]):
                items.append(re.sub(r"^\s*([-*]|\d+\.)\s", "", lines[i]))
                i += 1
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>")
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not lines[i].startswith(("#", "|")):
                para.append(lines[i])
                i += 1
            out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out)


PAGE = r"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Слепая разметка</title>
<style>
:root{--bg:#f7f7f5;--panel:#fff;--ink:#1d1d1b;--muted:#6b6b66;--line:#e2e1dc;--accent:#2f5bd3;--accent-ink:#fff;
--ok:#1f7a4d;--warn:#b25b00;--err:#b3261e;--code:#f0efea;--sel:#e8eefc}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#151514;--panel:#1e1e1c;--ink:#ecebe6;--muted:#a3a29b;
--line:#33332f;--accent:#7d9cf0;--accent-ink:#111;--ok:#5cc495;--warn:#e7a24d;--err:#f08a82;--code:#262624;--sel:#24304f}}
:root[data-theme=dark]{--bg:#151514;--panel:#1e1e1c;--ink:#ecebe6;--muted:#a3a29b;--line:#33332f;--accent:#7d9cf0;
--accent-ink:#111;--ok:#5cc495;--warn:#e7a24d;--err:#f08a82;--code:#262624;--sel:#24304f}
*{box-sizing:border-box}html,body{margin:0;background:var(--bg);color:var(--ink);
font:15px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
header{position:sticky;top:0;z-index:5;background:var(--panel);border-bottom:1px solid var(--line);
padding:10px 16px;display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center}
header h1{font-size:16px;margin:0}.progress{color:var(--muted)}.spacer{flex:1}
button{font:inherit;border:1px solid var(--line);background:var(--panel);color:var(--ink);border-radius:8px;
padding:6px 12px;cursor:pointer}button.primary{background:var(--accent);border-color:var(--accent);color:var(--accent-ink)}
button:disabled{opacity:.45;cursor:not-allowed}
.layout{display:grid;grid-template-columns:200px 1fr;gap:16px;max-width:1300px;margin:0 auto;padding:16px}
nav{position:sticky;top:64px;align-self:start;display:grid;grid-template-columns:repeat(2,1fr);gap:6px}
nav button{display:flex;justify-content:space-between;align-items:center;padding:6px 10px}
nav button.current{outline:2px solid var(--accent)}.dot{width:8px;height:8px;border-radius:50%;background:var(--line)}
.dot.done{background:var(--ok)}
main{min-width:0}.panel{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:16px;margin-bottom:16px}
.complaint{font-size:18px;font-weight:600;margin:4px 0 0}.label{color:var(--muted);font-size:13px;text-transform:uppercase;
letter-spacing:.04em}
.form{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}.form label{display:grid;gap:4px;font-size:14px}
select,textarea,input[type=search]{font:inherit;color:var(--ink);background:var(--bg);border:1px solid var(--line);
border-radius:8px;padding:6px 8px;width:100%}textarea{min-height:38px;resize:vertical}
.form .wide{grid-column:1/-1}.hint{color:var(--muted);font-size:13px}.error{color:var(--err);font-size:13px;min-height:18px}
.navrow{display:flex;gap:8px;justify-content:space-between;margin-top:8px}
details{border-top:1px solid var(--line);padding:8px 0}details>summary{cursor:pointer;font-weight:600}
details details{margin-left:12px}pre{background:var(--code);border-radius:8px;padding:10px;overflow:auto;max-height:420px;
font:12.5px/1.45 ui-monospace,SFMono-Regular,Menlo,monospace;white-space:pre-wrap;word-break:break-word;margin:6px 0}
code{background:var(--code);border-radius:4px;padding:0 4px;font-size:.92em}
.badge{display:inline-block;font-size:12px;border-radius:999px;padding:1px 8px;margin-left:6px;border:1px solid var(--line);
color:var(--muted);font-weight:500}.badge.err{color:var(--err);border-color:var(--err)}
.table{overflow:auto;max-height:420px;border:1px solid var(--line);border-radius:8px;margin:6px 0}
table{border-collapse:collapse;width:100%;font-size:13px}th,td{border-bottom:1px solid var(--line);padding:4px 8px;text-align:left;
vertical-align:top}th{position:sticky;top:0;background:var(--panel)}tr.own td{background:var(--sel)}
.tools{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin:6px 0}.rules{max-width:980px}
dialog{max-width:1000px;width:calc(100% - 32px);border:1px solid var(--line);border-radius:12px;background:var(--panel);
color:var(--ink);padding:0}dialog .inner{padding:16px 20px;max-height:80vh;overflow:auto}dialog .bar{display:flex;
justify-content:space-between;align-items:center;padding:10px 20px;border-bottom:1px solid var(--line)}
@media (max-width:760px){.layout{grid-template-columns:1fr}nav{position:static;grid-template-columns:repeat(5,1fr)}
.form{grid-template-columns:1fr}}
</style>
</head>
<body>
<header>
<h1>Слепая разметка: 20 карточек</h1><span class="progress" id="progress"></span><span class="spacer"></span>
<button id="rulesBtn">Правила</button><button id="copyBtn">Скопировать CSV</button>
<button class="primary" id="downloadBtn">Скачать ответы</button><button id="resetBtn">Сбросить</button>
</header>
<div class="layout"><nav id="nav"></nav><main id="main"></main></div>
<dialog id="rules"><div class="bar"><b>Правила разметки и таксономия</b><button id="closeRules">Закрыть</button></div>
<div class="inner rules">__INSTRUCTIONS__<hr>__TAXONOMY__</div></dialog>
<script type="application/json" id="cards">__CARDS__</script>
<script>
const CARDS = JSON.parse(document.getElementById('cards').textContent);
const STEPS = ['build_parse_prompt','parse_query','search_documents.rank','search_documents','build_answer_prompt','compose_answer'];
const TYPE_STEPS = {retrieval:['search_documents.rank'], prompt:['build_parse_prompt','build_answer_prompt'],
  model:['parse_query','compose_answer'], tool:['search_documents'], none:[]};
const KEY = 'kt2-blind-annotation-B-v1';
let answers = {}; let current = 0;
try { answers = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { answers = {}; }
function save(){ try { localStorage.setItem(KEY, JSON.stringify(answers)); } catch (e) {} render(false); }
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const pre = v => `<pre>${esc(JSON.stringify(v, null, 2))}</pre>`;
function complete(a){ return a && a.failure_type && a.replay_readiness && (a.failure_type === 'none' ? !a.root_step : TYPE_STEPS[a.failure_type].includes(a.root_step)); }
function catalog(title, data, owner){
  if (data == null) return `<details><summary>${title} <span class="badge">null — недоступно</span></summary></details>`;
  const id = 't' + Math.random().toString(36).slice(2);
  return `<details><summary>${title} <span class="badge">${data.rows.length} строк</span></summary>
  <div class="tools"><input type="search" placeholder="Фильтр по любому полю" data-filter="${id}" style="max-width:280px">
  <label><input type="checkbox" data-own="${id}"> только документы пользователя ${esc(owner)}</label></div>
  <div class="table"><table id="${id}"><thead><tr>${data.columns.map(c=>`<th>${esc(c)}</th>`).join('')}</tr></thead><tbody>
  ${data.rows.map(r=>`<tr class="${r[1]===owner?'own':''}" data-owner="${esc(r[1])}">${r.map(v=>`<td>${esc(typeof v==='object'&&v!==null?JSON.stringify(v):v)}</td>`).join('')}</tr>`).join('')}
  </tbody></table></div></details>`;
}
function stepBlock(name, s){
  if (!s) return `<details><summary>${name} <span class="badge">не выполнялся</span></summary></details>`;
  const err = s.level === 'ERROR' ? `<span class="badge err">ERROR ${esc(s.status_message||'')}</span>` : '';
  const parts = [];
  for (const k of ['input','output']) parts.push(k in s ? `<details ${k==='output'?'open':''}><summary>${k}</summary>${pre(s[k])}</details>` : `<details><summary>${k} <span class="badge">скрыто</span></summary></details>`);
  if (s.metadata && Object.keys(s.metadata).length) parts.push(`<details><summary>metadata</summary>${pre(s.metadata)}</details>`);
  return `<details open><summary>${name}${err}</summary>${parts.join('')}</details>`;
}
function render(full = true){
  const done = CARDS.filter(c => complete(answers[c.id])).length;
  document.getElementById('progress').textContent = `Готово ${done} из ${CARDS.length}`;
  document.getElementById('nav').innerHTML = CARDS.map((c,i)=>`<button class="${i===current?'current':''}" data-go="${i}">${c.id}<span class="dot ${complete(answers[c.id])?'done':''}"></span></button>`).join('');
  if (!full) return;
  const c = CARDS[current]; const a = answers[c.id] || {};
  const steps = c.steps || {};
  const ordered = STEPS.filter(s => s in steps).concat(Object.keys(steps).filter(s => !STEPS.includes(s)));
  const owner = (c.metadata||{}).user_id;
  document.getElementById('main').innerHTML = `
  <section class="panel"><div class="label">Жалоба инженера (${c.id})</div><p class="complaint">${esc(c.complaint)}</p></section>
  <section class="panel"><div class="form">
    <label>Вид сбоя<select id="ft"><option value="">—</option>${['retrieval','prompt','model','tool','none'].map(v=>`<option ${a.failure_type===v?'selected':''}>${v}</option>`).join('')}</select></label>
    <label>Корневой шаг<select id="rs"><option value="">—</option>${STEPS.map(v=>`<option ${a.root_step===v?'selected':''}>${v}</option>`).join('')}</select></label>
    <label>Готовность к проверке<select id="rr"><option value="">—</option>${['ready','missing_inputs','unclear'].map(v=>`<option ${a.replay_readiness===v?'selected':''}>${v}</option>`).join('')}</select></label>
    <label class="wide">Комментарий (необязательно: поле и значение, на которые вы опирались)<textarea id="cm">${esc(a.comment||'')}</textarea></label>
  </div><div class="error" id="err"></div>
  <div class="navrow"><button id="prev" ${current===0?'disabled':''}>← Предыдущая</button><button class="primary" id="next">${current===CARDS.length-1?'К началу':'Следующая →'}</button></div></section>
  <section class="panel"><div class="label">Запрос и сессия</div>${pre(c.session)}<div class="label">Метаданные трейса</div>${pre(c.metadata)}</section>
  <section class="panel"><div class="label">Шаги агента</div>${ordered.map(s=>stepBlock(s, steps[s])).join('')}</section>
  <section class="panel"><div class="label">Итог агента</div>${pre(c.final)}</section>
  <section class="panel"><div class="label">Источник и снимок индекса</div>${catalog('Каталог источника', c.source, owner)}${catalog('Снимок индекса', c.index, owner)}</section>
  <section class="panel"><div class="label">Код на git_sha</div>${c.code_reference==null?'<p class="hint">null — недоступно</p>':pre(c.code_reference)}</section>`;
  const ft = document.getElementById('ft'), rs = document.getElementById('rs'), rr = document.getElementById('rr'), cm = document.getElementById('cm');
  function sync(){
    const allowed = TYPE_STEPS[ft.value] || STEPS;
    for (const o of rs.options) o.disabled = o.value !== '' && !!ft.value && !allowed.includes(o.value);
    if (ft.value === 'none') rs.value = ''; rs.disabled = ft.value === 'none';
    if (ft.value && ft.value !== 'none' && rs.value && !allowed.includes(rs.value)) rs.value = '';
    answers[c.id] = {failure_type: ft.value, root_step: rs.value, replay_readiness: rr.value, comment: cm.value};
    const e = document.getElementById('err');
    e.textContent = ft.value && ft.value !== 'none' && !rs.value ? 'Выберите корневой шаг, соответствующий виду сбоя.' : '';
    save();
  }
  [ft, rs, rr].forEach(x => x.addEventListener('change', sync)); cm.addEventListener('input', sync);
  if (a.failure_type) { const allowed = TYPE_STEPS[a.failure_type]; for (const o of rs.options) o.disabled = o.value !== '' && !allowed.includes(o.value); rs.disabled = a.failure_type === 'none'; }
  document.getElementById('prev').onclick = () => { current--; render(); window.scrollTo(0,0); };
  document.getElementById('next').onclick = () => { current = (current + 1) % CARDS.length; render(); window.scrollTo(0,0); };
  document.querySelectorAll('[data-filter]').forEach(inp => inp.addEventListener('input', () => filter(inp.dataset.filter)));
  document.querySelectorAll('[data-own]').forEach(box => box.addEventListener('change', () => filter(box.dataset.own)));
}
function filter(id){
  const q = (document.querySelector(`[data-filter="${id}"]`).value || '').toLowerCase();
  const own = document.querySelector(`[data-own="${id}"]`).checked;
  const owner = (CARDS[current].metadata||{}).user_id;
  document.querySelectorAll(`#${id} tbody tr`).forEach(tr => { tr.style.display = (!q || tr.textContent.toLowerCase().includes(q)) && (!own || tr.dataset.owner === owner) ? '' : 'none'; });
}
function csv(){
  const cell = v => /[",\n]/.test(v) ? `"${String(v).replace(/"/g,'""')}"` : String(v);
  return ['id,failure_type,root_step,replay_readiness,comment'].concat(CARDS.map(c => { const a = answers[c.id] || {};
    return [c.id, a.failure_type||'', a.failure_type==='none'?'':(a.root_step||''), a.replay_readiness||'', a.comment||''].map(cell).join(','); })).join('\n') + '\n';
}
function ready(){ const left = CARDS.filter(c => !complete(answers[c.id])).map(c => c.id);
  if (left.length && !confirm(`Не размечены полностью: ${left.join(', ')}. Всё равно выгрузить?`)) return false; return true; }
document.getElementById('nav').addEventListener('click', e => { const b = e.target.closest('[data-go]'); if (b) { current = +b.dataset.go; render(); window.scrollTo(0,0); } });
document.getElementById('downloadBtn').onclick = () => { if (!ready()) return; const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([csv()], {type:'text/csv'})); a.download = 'labels.csv'; a.click(); };
document.getElementById('copyBtn').onclick = async () => { if (!ready()) return; try { await navigator.clipboard.writeText(csv()); alert('CSV скопирован'); } catch (e) { prompt('Скопируйте CSV вручную:', csv()); } };
document.getElementById('resetBtn').onclick = () => { if (confirm('Стереть все ответы в этом браузере?')) { answers = {}; save(); render(); } };
document.getElementById('rulesBtn').onclick = () => document.getElementById('rules').showModal();
document.getElementById('closeRules').onclick = () => document.getElementById('rules').close();
render();
</script>
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cards", type=Path, default=SERVICE / "annotation" / "blind_cards.jsonl")
    parser.add_argument("--out", type=Path, default=SERVICE / "annotation" / "form.html")
    args = parser.parse_args()
    cards = [json.loads(line) for line in args.cards.read_text(encoding="utf-8").splitlines() if line.strip()]
    taxonomy = markdown((SERVICE / "taxonomy.md").read_text(encoding="utf-8"))
    data = json.dumps(cards, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    page = (PAGE.replace("__INSTRUCTIONS__", INSTRUCTIONS).replace("__TAXONOMY__", taxonomy)
            .replace("__CARDS__", data))
    args.out.write_text(page, encoding="utf-8", newline="\n")
    print(f"{args.out}: {len(cards)} карточек")


if __name__ == "__main__":
    main()
