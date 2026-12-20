const $ = selector => document.querySelector(selector)
const all = selector => [...document.querySelectorAll(selector)]
const data = JSON.parse($('#data').textContent)
const modes = {baseline:'B0', hypotheses:'Гипотезы', service:'Сервис'}
const statuses = {confirmed:'Подтверждено', probable:'Предварительно', unresolved:'Без диагноза'}
const escalated = r => r.status==='probable' || r.status==='unresolved'
const kinds = {retrieval:'Поиск', tool:'Инструмент', prompt:'Промпт', model:'Модель', none:'Нет сбоя'}
const labels = ['P50','P95','Максимум']
const pageSize = 12
let tab = 'overview', mode = 'service', source = data.runs[0][0]
const suite = {dev15:'dev 1.5', defense:'«Новые запросы»', pairs:'«Одинаковые жалобы»'}[data.suite] || data.suite
let runs, groups, filtered, page, threshold, maxTime
let sortKey = 'duration_ms', descending = true

const num = (v, digits=0) => v.toLocaleString('ru-RU', {maximumFractionDigits:digits, minimumFractionDigits:digits})
const time = ms => ms >= 1000 ? num(ms/1000,2)+' с' : num(ms, ms < 0.1 ? 4 : 2)+' мс'
const money = v => '$'+num(v,6)
const sum = values => values.reduce((s,x) => s+x,0)
const pct = (n,total) => num(100*n/total,1)+'%'
const esc = s => String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const metric = () => $('#measure').value
const statusText = s => `<span class="status ${s}">${statuses[s]}</span>`
const diagnosis = (step,kind) => step ? `${kinds[kind]} (<code>${esc(step)}</code>)` : kinds[kind] || 'Нет диагноза'
function miss(r) {
  const gold = data[source].gold[r.case_id]
  return gold && (r.step!==gold[0] || r.kind!==gold[1])
}
const link = (url,title) => `<a href="${esc(url)}" target="_blank" rel="noopener">${title} ↗</a>`

function quantile(values,p) {
  const sorted = [...values].sort((a,b) => a-b)
  return sorted[Math.ceil(p*values.length)-1]
}

function format(value) {
  if (metric().endsWith('_ms')) return time(value)
  if (metric()==='cost_usd') return money(value)
  return num(value)
}

function drawChart() {
  const key = metric()
  const values = runs.map(r => r[key])
  const peak = Math.max(...values)
  const p95 = quantile(values,0.95)
  const stats = [quantile(values,0.5), p95, peak]
  $('#stats').innerHTML = stats.map((n,i) => `<div><small>${labels[i]}</small><b>${format(n)}</b></div>`).join('')
  $('#legend').innerHTML = 'Повтор '+[1,2,3].map(n => `<span class="series s${n}">${n}</span>`).join('')
  const chart = $('#chart')
  if (!peak) {
    chart.innerHTML = `<div class="zero">${key==='cost_usd' ? 'Расходов на модель нет' : 'Агент повторно не запускался'}</div>`
    return
  }
  const scale = 10**Math.floor(Math.log10(peak))
  const axisStep = [0.2,0.25,0.4,0.5,0.6,0.8,1,1.5,2,2.5].find(x => x*scale*5>=peak)*scale
  const cap = axisStep*5
  const peakRun = values.filter(v => v===peak).length===1 ? runs[values.indexOf(peak)] : null
  const height = n => 100*n/cap
  const groupsHtml = groups.map((group,i) => {
    const id = group[0].case_id
    const top = group.reduce((a,b) => a[key]>b[key] ? a : b)
    const bars = group.map(r => {
      const tone = r===peakRun ? 'high' : r[key]===0 ? 'empty-bar' : ''
      return `<i data-id="${r.analysis_id}" class="s${r.repeat} ${tone}" style="height:${height(r[key])}%"></i>`
    }).join('')
    const mark = top===peakRun ? `<span class="peak" style="bottom:${height(peak)}%;left:${(top.repeat-0.5)*100/3}%">${id}</span>` : ''
    const tick = i%5===0 ? `<small>${id}</small>` : ''
    const info = group.map(r => `№${r.repeat}  ${format(r[key])}`).join('  ')
    return `<button class="bars" data-id="${top.analysis_id}" data-group="${i}" aria-label="${id}  ${info}">${bars}${tick}${mark}</button>`
  }).join('')
  const ticks = [0,0.2,0.4,0.6,0.8,1].map(p => {
    const v = p*cap
    const tick = n => Number(n.toFixed(4)).toLocaleString('ru-RU',{maximumFractionDigits:4})
    const value = key==='cost_usd' ? '$'+num(v,4) :
      key.endsWith('_ms') ? (cap>=1000 ? tick(v/1000)+' с' : tick(v)+' мс') : tick(v)
    return `<div class="gridline" style="bottom:${100*p}%"><span>${value}</span></div>`
  }).join('')
  chart.innerHTML = ticks + `<div class="reference" style="bottom:${height(p95)}%"><span>P95</span></div>${groupsHtml}`
}

function drawStatuses() {
  $('#total').textContent = num(runs.length)+' разборов'
  $('#scope').textContent = `Кейсов ${groups.length}, повторов ${groups[0].length}`
  $('#map').innerHTML = groups.map((group,i) =>
    `<button data-group="${i}" data-id="${group[0].analysis_id}" aria-label="${group[0].case_id}  ${group.map(r => statuses[r.status]).join(', ')}">
      ${group.map(r => `<i data-id="${r.analysis_id}" class="${r.status}"></i>`).join('')}
    </button>`).join('')
  const toReview = runs.filter(escalated).length
  $('#statuses').innerHTML = Object.keys(statuses).map(status => {
    const n = runs.filter(r => r.status===status).length
    return `<button data-status="${status}">${statusText(status)}<b>${n}</b><span>${pct(n,runs.length)}</span></button>`
  }).join('') + `<button data-status="escalated" title="Предварительные выводы и разборы без диагноза">
    <span>Всего инженеру</span><b>${toReview}</b><span>${pct(toReview,runs.length)}</span></button>`
}

function drawRail() {
  const steps = runs.map(r => r.steps)
  const costs = runs.map(r => r.cost_usd)
  const errors = sum(runs.map(r => r.tool_errors))
  const stops = runs.filter(r => r.termination.includes('budget')).length
  const repeats = runs.map(r => r.replay_count)
  const items = [
    ['Цена в среднем', money(sum(costs)/runs.length), 'Всего '+money(sum(costs))],
    ['Шагов в среднем', num(sum(steps)/runs.length,2), `P95 ${quantile(steps,0.95)}, макс. ${Math.max(...steps)}`],
    ['Ошибки инструментов', num(100*errors/sum(steps),2)+'%', `${errors} из ${num(sum(steps))} вызовов`],
    ['Запуски агента', num(sum(repeats)), `По ${num(sum(repeats)/runs.length,2)} на разбор`],
    ['Остановки по бюджету', num(stops), `Из ${runs.length} разборов`]
  ]
  $('#rail').innerHTML = items.map(([name,value,detail]) =>
    `<div><span>${name}</span><b>${value}</b><small>${detail}</small></div>`).join('')
}

function filterRuns() {
  const filter = $('#filter').value
  const q = $('#query').value.trim().toLowerCase()
  filtered = runs.filter(r => {
    if (q && ![r.case_id,r.step,r.trace_id,r.analysis_id].join(' ').toLowerCase().includes(q)) return false
    if (filter==='mismatch') return miss(r)
    if (filter==='escalated') return escalated(r)
    if (filter==='service_error') return r.termination==='service_error'
    if (filter==='errors') return r.tool_errors>0
    if (filter==='tail') return r.duration_ms>threshold
    return filter==='all' || filter===r.status
  })
  filtered.sort((a,b) => {
    const d = sortKey==='case_id' ? a.case_id.localeCompare(b.case_id) : a[sortKey]-b[sortKey]
    return descending ? -d : d
  })
  page=0
  drawList()
}

function drawList() {
  const count = filtered.length
  $('#count').textContent = count===runs.length ? count : count+' из '+runs.length
  $('#empty').hidden = $('#pages').hidden = true
  $('#export').disabled = !count
  all('[data-sort]').forEach(b => b.parentElement.setAttribute('aria-sort',
    b.dataset.sort===sortKey ? (descending?'descending':'ascending') : 'none'))
  const start = page*pageSize
  const part = filtered.slice(start,start+pageSize)
  $('#list tbody').innerHTML = part.map(r => `<tr data-id="${r.analysis_id}">
    <td><button aria-label="Разбор ${r.case_id}, повтор ${r.repeat}">${r.case_id}</button></td>
    <td>${r.repeat}</td><td>${statusText(r.status)}</td>
    <td>${kinds[r.kind] || 'Не определён'}</td><td><code>${esc(r.step || 'Не выбран')}</code></td>
    <td>${r.steps}</td><td class="${r.tool_errors?'bad':''}">${r.tool_errors}</td>
    <td>${num(r.cost_usd,6)}</td>
    <td><div class="duration">${time(r.duration_ms)}<span><i class="${r.duration_ms>threshold?'high':''}" style="width:${r.duration_ms*100/maxTime}%"></i></span></div></td>
    <td>›</td></tr>`).join('')
  $('#empty').hidden = !!count
  $('#pages').hidden = count<=pageSize
  $('#pages').innerHTML = `<span>${start+1}…${start+part.length} из ${count}</span>
    <button data-page="-1" ${page?'':'disabled'}>← Назад</button>
    <button data-page="1" ${start+pageSize>=count?'disabled':''}>Далее →</button>`
}

function download() {
  const keys = ['case_id','repeat','status','step','kind','duration_ms','intake_ms','cost_usd','steps',
                'tool_errors','replay_count','model_calls','termination','analysis_id','trace_id']
  const csv = [keys.join(','),...filtered.map(r => keys.map(k => r[k]).join(','))].join('\n')
  const url = URL.createObjectURL(new Blob([csv], {type:'text/csv;charset=utf-8'}))
  const a = document.createElement('a')
  a.href = url
  a.download = `${source}-${mode}.csv`
  a.click()
  setTimeout(()=>URL.revokeObjectURL(url),1000)
}

function showRun(id) {
  const r = runs.find(row => row.analysis_id===id)
  const group = groups.find(g => g[0].case_id===r.case_id)
  const dialog = $('dialog')
  const steps = r.spans.map(([name,start,duration,error]) => {
    const left = Math.min(99.5,100*start/r.duration_ms)
    const width = Math.min(100-left,100*duration/r.duration_ms)
    return `<div class="span-row ${error?'bad':''}"><code>${esc(name)}${error?' ('+esc(error)+')':''}</code>
      <span><i style="left:${left}%;width:${width}%"></i></span><span>${time(duration)}</span></div>`
  })
  const gold = data[source].gold[r.case_id]
  const expected = !gold ? 'Кейс вне M1' : miss(r)
    ? `<span class="bad">В наборе ${suite} ожидается ${diagnosis(...gold)}</span>` : `Шаг и вид сбоя совпали с разметкой ${suite}`
  const buttons = group.map(row =>
    `<button data-id="${row.analysis_id}" aria-pressed="${row===r}">Повтор ${row.repeat}<b>${time(row.duration_ms)}</b></button>`)
  dialog.innerHTML = `<div class="dialog-head row">
      <h2 id="detail-title">${r.case_id}, повтор ${r.repeat}</h2>
      <button aria-label="Закрыть" id="close">×</button></div>
    <div class="detail">
      <div class="row report">${statusText(r.status)} <div>${diagnosis(r.step,r.kind)}</div></div>
      ${r.termination==='service_error' ? '<p class="bad">Ошибка диагноста. Разбор передан инженеру.</p>' : ''}
      <small>${expected}</small>
      <div class="repeat">${buttons.join('')}</div>
      <div class="facts">
        <span>Приём <b>${time(r.intake_ms)}</b></span><span>Цена <b>${money(r.cost_usd)}</b></span>
        <span>Вызовов инструментов <b>${r.steps}</b></span><span>Ошибок <b>${r.tool_errors}</b></span>
      </div>
      <h3>Трейс разбора <small>(${steps.length})</small></h3>
      <div class="timeline">${steps.join('')}</div>
      <div class="ids"><div>analysis_id <code>${esc(r.analysis_id)}</code></div>
        <div>trace_id <code>${esc(r.trace_id)}</code></div></div>
      ${source==='replay' ? '' : `<div class="links">${link(data.project+'/traces/'+r.analysis_id,'Трейс разбора')}
        ${link(data.agent+'/traces/'+r.agent,'Трейс агента')}</div>`}
    </div>`
  if (!dialog.open) dialog.showModal()
  else dialog.querySelector('[aria-pressed=true]').focus()
  $('#close').onclick = () => dialog.close()
}

function compare() {
  const sets = Object.keys(modes).map(m => data[source][m])
  const line = (label,cells) => `<tr><th>${label}</th>${cells.map(c => `<td>${c}</td>`).join('')}</tr>`
  const names = Object.values(modes)
  const score = ([n,total]) => total ? `${n}/${total} <small>${pct(n,total)}</small>` : 'Нет случаев'
  const checks = [
    line('Подтвердили верный диагноз (M3)',sets.map(s => score(s.checks.M3))),
    line('Ошиблись среди подтверждённых (M4)',sets.map(s => score(s.checks.M4))),
    line('Распознали исправный ответ (M6)',sets.map(s => score(s.checks.M6)))
  ]
  const pairs = data[source].pairs
  if (pairs) {
    const results = Object.keys(modes).map(mode => pairs[mode])
    checks.push(line('Оба ответа в паре верны',results.map(p => score([p.correct,p.n]))))
    checks.push(line('Ложные тревоги на исправных запусках',results.map(p => p.false_alarms.length)))
    checks.push(line('Отказы на исправных запусках',results.map(p => p.refusals_on_controls.length)))
  }
  const quality = sets[0].quality.map((_,i) =>
    line(i===3?'Консенсус':'Повтор '+(i+1),sets.map(s => score(s.quality[i]))))
  const spread = sets.map(s => {
    const values = s.quality.slice(0,-1).map(([n,total]) => n/total)
    return num((Math.max(...values)-Math.min(...values))*100,2)+' п. п.'
  })
  const formatCell = v => esc(v).replace(/(\d)\.(\d)/g,'$1,$2')
  const misses = sets.map((s,i) => {
    const n = new Set(s.runs.filter(miss).map(r => r.case_id)).size
    return `<button data-misses="${Object.keys(modes)[i]}">${n} ↗</button>`
  })
  const metrics = Object.keys(sets[0].metrics).map(label =>
    line(label.replaceAll('\x60',''),sets.map(s => formatCell(s.metrics[label]))))
  const ttft = source==='replay' ? 'Ответы модели читаем из журнала.' :
    data[source].model ? 'Модель возвращает ответ целиком, без потока токенов.' : 'Модель отключена.'
  $('#compare').innerHTML = `<div class="panel scroll"><table class="matrix">
      <thead>${line('Совпали шаг и вид сбоя (M1)',names)}</thead>
      <tbody>${quality.join('')}${line('Разброс между повторами',spread)}${line('Кейсы с ошибкой M1 хотя бы в одном повторе',misses)}</tbody>
      <thead>${line('Итог трёх повторов',names)}</thead>
      <tbody>${checks.join('')}</tbody>
      <thead>${line('Телеметрия',names)}</thead>
      <tbody>${metrics.join('')}</tbody>
    </table></div>
    <div class="notes">
      ${pairs ? '<p>В паре совпадают запрос и жалоба. В одном запуске нужно указать вид сбоя и шаг, в другом распознать верный ответ. Если сервис воздержался от диагноза, пара не засчитывается.</p>' : ''}
      <p>В M1 входят кейсы с размеченной парой «шаг и вид сбоя». Для консенсуса берём совпавший диагноз хотя бы в двух повторах. Разброс равен разнице между лучшим и худшим результатом.</p>
      <p>Инженеру передаём предварительные выводы и разборы без диагноза, включая ошибки диагноста. По консенсусу считаем одно решение на кейс. Если ни один вывод не набрал большинства, кейс тоже уходит инженеру.</p>
      <p>P50 и P95 до первого токена (TTFT) неприменимы. ${ttft} Полное время (E2E) измеряем от приёма заявки до готовности отчёта. Для трёх повторов считаем время от старта первого до конца последнего.</p>
      <p>В числе вызовов учитываем и обращения к модели. Стоимость рассчитываем по тарифам прогона. Если расход токенов неизвестен, в сумму входит резерв.</p>
    </div>`
}

function check() {
  const checks = runs.filter(r => r.check)
  let matches=0, correct=0, failures=0
  const rows = checks.map(r => {
    const {prediction,gold,evidence} = r.check
    if (!prediction) {
      failures++
      return `<tr data-id="${r.analysis_id}"><td><button>${r.case_id}</button></td>
        <td>${esc(evidence)}</td><td>Нет прогноза</td><td>Отказ сервиса</td>
        <td class="bad">${diagnosis(...gold)}</td></tr>`
    }
    const [step,kind,status] = prediction
    const match = r.step===step && r.kind===kind && r.status===status
    const ok = r.step===gold[0] && r.kind===gold[1]
    matches += Number(match)
    correct += Number(ok)
    return `<tr data-id="${r.analysis_id}"><td><button>${r.case_id}</button></td>
      <td>${esc(evidence)}</td><td>${diagnosis(step,kind)}<br>${statusText(status)}</td>
      <td>${match?'Совпал':diagnosis(r.step,r.kind)+' '+statusText(r.status)}</td>
      <td class="${ok?'':'bad'}">${ok?'Верно':diagnosis(...gold)}</td></tr>`
  })
  $('#check').innerHTML = `<div class="notes">
    <p>${esc(data[source].all_checks)}</p>
    <p>Диагноз восстанавливаем по выходам правил, проверке эталона и повторам агента. С отчётом сверяем шаг, вид сбоя и статус. В таблице показываем первый запуск выбранных примеров. С разметкой ${suite} сравниваем шаг и вид сбоя из отчёта.</p>
    <h2>Совпало с отчётом ${matches}/${checks.length-failures}, с разметкой ${correct}/${checks.length}</h2>
    ${failures ? `<p>Отказов до прогноза ${failures}. Учитываем их только при сравнении с разметкой.</p>` : ''}</div>
    <div class="panel scroll"><table class="checks"><thead><tr><th>Кейс</th><th>Наблюдение</th>
    <th>Прогноз</th><th>Отчёт</th><th>Разметка ${suite}</th></tr></thead><tbody>${rows.join('')}</tbody></table></div>`
}

function render() {
  const active = tab==='overview'?mode:'service'
  runs = data[source][active].runs
  const cases = [...new Set(runs.map(r => r.case_id))]
  groups = cases.map(id => runs.filter(r => r.case_id===id))
  threshold = quantile(runs.map(r => r.duration_ms),0.95)
  maxTime = Math.max(...runs.map(r => r.duration_ms))
  document.title = $(`[data-tab="${tab}"]`).textContent+' ('+suite+')'
  $('#notice').hidden = source!=='replay'
  $('#origin').textContent = `Выборка ${suite}. ` + (data.source==='Langfuse' && source!=='replay' ? 'Метрики из Langfuse, шаги из журналов.' : 'Метрики и шаги из журналов.')
  $('.modes').hidden = tab!=='overview'
  all('[data-mode]').forEach(b => b.setAttribute('aria-pressed',b.dataset.mode===mode))
  all('[data-tab]').forEach(b => b.setAttribute('aria-pressed',b.dataset.tab===tab))
  all('main section').forEach(s => s.hidden = s.id!==tab)
  if (tab==='compare') return compare()
  if (tab==='check') return check()
  drawChart()
  drawStatuses()
  drawRail()
  filterRuns()
}

function showTip(event) {
  const b = event.target.closest('[data-group]')
  const tip = $('#tip')
  if (!b) return tip.hidden=true
  const group = groups[b.dataset.group]
  const bounds = b.getBoundingClientRect()
  tip.innerHTML = `<b>${group[0].case_id}</b>`+group.map(r =>
    `<div>№${r.repeat}  ${statusText(r.status)} <b>${format(r[metric()])}</b></div>`).join('')
  tip.hidden = false
  tip.style.left = Math.max(8,Math.min(innerWidth-tip.offsetWidth-8,bounds.left-tip.offsetWidth/2))+'px'
  tip.style.top = (bounds.top>tip.offsetHeight+12 ? bounds.top-tip.offsetHeight-8 : bounds.bottom+8)+'px'
}

function reset() {
  $('#query').value=''
  $('#filter').value='all'
}

$('#source').innerHTML = data.runs.map(([id,label]) => `<option value="${id}">${esc(label)}</option>`).join('')
function openView() {
  const params = new URLSearchParams(location.hash.slice(1))
  const view = params.get('tab') || location.hash.slice(1)
  tab = ['overview', 'compare', 'check'].includes(view) ? view : 'overview'
  source = data.runs.find(([id]) => id === params.get('source'))?.[0] || data.runs[0][0]
  $('#source').value = source
  reset()
  render()
}
window.addEventListener('hashchange', openView)
$('#external').href = data.project+'/traces'
$('#source').onchange = e => { source=e.target.value; reset(); render() }
$('#measure').onchange = drawChart
$('#export').onclick = download
$('#reset').onclick = () => { reset(); filterRuns() }
$('#query').oninput = $('#filter').onchange = filterRuns
$('dialog').onclick = e => { if (e.target===$('dialog')) $('dialog').close() }
document.addEventListener('pointerover',showTip)
document.addEventListener('focusin',showTip)
window.addEventListener('scroll',() => $('#tip').hidden=true)
document.addEventListener('click',event => {
  const el = event.target.closest('[data-id]') || event.target.closest('button')
  if (!el) return
  const d = el.dataset
  if (d.id) { $('#tip').hidden=true; showRun(d.id) }
  if (d.tab) { tab=d.tab; render() }
  if (d.mode) { mode=d.mode; reset(); render() }
  if (d.misses) {
    tab='overview'
    mode=d.misses
    reset()
    $('#filter').value='mismatch'
    render()
    $('.journal').scrollIntoView({block:'start'})
  }
  if (d.status) {
    reset()
    $('#filter').value = d.status
    filterRuns()
    $('.journal').scrollIntoView({block:'start'})
  }
  if (d.sort) {
    descending = d.sort===sortKey ? !descending : d.sort!=='case_id'
    sortKey = d.sort
    filterRuns()
  }
  if (d.page) {
    page += Number(d.page)
    drawList()
    $('.journal').scrollIntoView({block:'start'})
  }
})
openView()
