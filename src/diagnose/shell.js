// Общая навигация. В скачанном отчёте запросов к серверу нет.
const workspace=(()=>{
  const page=document.body.dataset.screen
  const report=page==='report'
  const online=!report || (location.protocol!=='file:' && /^\/analyses\/[\da-f-]{36}\/report\.html$/.test(location.pathname))
  const icons={
    plus:'M12 4v16M4 12h16',close:'M6 6l12 12M6 18 18 6',down:'m6 9 6 6 6-6',
    menu:'M7 6h14M3 6h.2M7 12h14M3 12h.2M7 18h14M3 18h.2',
    hide:'M19 3v18M12 5l-7 7 7 7',history:'M3 4v5h5M3.7 8a9 9 0 1 1-.3 7M12 7v5l3.5 2',
    search:'M20 20l-5-5M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0Z',
    folder:'M3 5h6l2 2h10v12H3V5Z',
    file:'M6 3h8l4 4v14H6ZM13 3v6h5M9 13h6M9 17h4',
    link:'M9 15l6-6M7.5 10 5 12.5a4.6 4.6 0 0 0 6.5 6.5l2.5-2.5M10 7.5 12.5 5a4.6 4.6 0 0 1 6.5 6.5L16.5 14',
    layers:'m12 3 10 5-10 5L2 8Zm-10 9 10 5 10-5m-20 4 10 5 10-5',
    help:'M4 6c3-1 5-1 8 1 3-2 5-2 8-1v13c-3-1-5-1-8 1-3-2-5-2-8-1ZM12 7v13',
    up:'M12 20V4M5 11l7-7 7 7',
    settings:'M10 2h4l.5 2.7 2.3 1.2 2.5-.8 2 3.5-2 1.9v3l2 1.9-2 3.5-2.5-.8-2.3 1.2L14 22h-4l-.5-2.7-2.3-1.2-2.5.8-2-3.5 2-1.9v-3l-2-1.9 2-3.5 2.5.8 2.3-1.2ZM15.5 12a3.5 3.5 0 1 1-7 0 3.5 3.5 0 0 1 7 0Z',
    check:'m5 12 4 4 10-10',download:'M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5',
    copy:'M8 8h12v13H8zM4 16V3h12',arrow:'M4 12h16m-7-7 7 7-7 7'
  }
  const icon=name=>'<svg class="ui-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="'+icons[name]+'"/></svg>'
  const id=name=>document.getElementById(name)
  const valid=key=>typeof key==='string'&&/^[\da-f]{8}(?:-[\da-f]{4}){3}-[\da-f]{12}$/i.test(key)
  function read(key,fallback){
    try{return JSON.parse(localStorage.getItem(key))??fallback}catch{return fallback}
  }
  function save(key,value){try{localStorage.setItem(key,JSON.stringify(value))}catch{}}
  function stored(){
    const jobs=read('analyses',[])
    return Array.isArray(jobs)?jobs.filter(j=>valid(j?.id)&&Number.isFinite(j.at)).slice(0,32):[]
  }
  async function getStatus(key){
    const r=await fetch('/analyses/'+key+'?brief=true',{cache:'no-store'})
    if(r.status===404)return null
    if(!r.ok)throw Error()
    return r.json()
  }
  function bind(){
    document.querySelectorAll('[data-icon]').forEach(el=>el.innerHTML=icon(el.dataset.icon))
    document.querySelectorAll('dialog').forEach(d=>{
      d.querySelector('button[data-close]')?.addEventListener('click',()=>d.close())
      d.addEventListener('click',e=>{if(e.target===d&&e.target===d.closest('dialog')){
        const b=d.getBoundingClientRect()
        if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)d.close()
      }})
    })
  }
  document.addEventListener('DOMContentLoaded',bind)
  if(!online)return {icon,online}
  const doc=document.documentElement, mobile=matchMedia('(max-width:900px)')
  const mark='<span class="prism" aria-hidden="true"></span>'
  const section=(name,label,symbol)=>'<details open hidden id="'+name+'" class="rail-group"><summary>'+icon(symbol)+label+icon('down')+'</summary><div></div></details>'
  const shortcut=/Mac/.test(navigator.platform)?'⌘ K':'Ctrl K'
  document.body.insertAdjacentHTML('afterbegin',`
    <div id="mobile-nav" role="banner">${mark}<button type="button" id="menu" aria-controls="rail" aria-label="Открыть меню" aria-expanded="false">${icon('menu')}</button></div>
    <div id="shade"></div>
    <nav id="rail" aria-label="Главное меню">
      <div class="rail-top">
        <a href="/" class="rail-logo" aria-label="К новому разбору">${mark}</a>
        <button type="button" id="collapse" class="rail-icon on-wide" aria-label="Свернуть меню" title="Свернуть меню">${icon('hide')}</button>
        <button type="button" id="dismiss" class="rail-icon on-mobile" aria-label="Закрыть меню">${icon('close')}</button>
      </div>
      <div class="rail-body">
        <a class="rail-action" href="/" id="new-analysis" title="Новый разбор" aria-label="Новый разбор">${icon('plus')}<span>Новый разбор</span></a>
        <button type="button" class="rail-action" id="find" title="Найти разбор" aria-label="Найти разбор">${icon('search')}<span>Найти разбор</span><kbd>${shortcut}</kbd></button>
        ${section('recent','История','history')}
        ${section('sample-list','Примеры жалоб','help')}
      </div>
      <div class="rail-bottom"><a class="rail-action" href="/setup" id="setup-link" aria-label="Настройка проекта" title="Настройка проекта"><i>${icon('settings')}</i><span>Настройка проекта</span></a></div>
    </nav>
    <dialog id="lookup" aria-labelledby="find-title">
      <div class="dialog-top"><h2 id="find-title">Найти разбор</h2><button data-close aria-label="Закрыть поиск">${icon('close')}</button></div>
      <input type="search" id="query-history" aria-label="Поиск по истории" placeholder="Жалоба, проект или ID трейса">
      <div id="lookup-list"></div>
    </dialog>`)
  if(page==='setup')id('setup-link').setAttribute('aria-current','page')
  function mini(flag){
    doc.classList.toggle('mini',flag)
    document.querySelector('.rail-logo').setAttribute('aria-label',flag&&!mobile.matches?'Развернуть меню':'К новому разбору')
  }
  mini(read('miniMenu',false)===true)
  id('collapse').onclick=()=>{
    mini(true);save('miniMenu',true)
    document.querySelector('.rail-logo').focus()
  }
  document.querySelector('.rail-logo').onclick=e=>{
    if(doc.classList.contains('mini')&&!mobile.matches){e.preventDefault();mini(false);save('miniMenu',false)}
  }
  function drawer(open){
    doc.classList.toggle('drawer',open)
    id('menu').setAttribute('aria-expanded',String(open))
    document.querySelector('main').inert=open
    const tools=document.querySelector('.top')
    if(tools)tools.inert=open
    id('mobile-nav').inert=open
    if(open)id('dismiss').focus()
    else if(mobile.matches)id('menu').focus()
  }
  id('menu').onclick=()=>drawer(true)
  id('dismiss').onclick=id('shade').onclick=()=>drawer(false)
  mobile.addEventListener('change',()=>{if(doc.classList.contains('drawer'))drawer(false);mini(read('miniMenu',false)===true)})
  id('rail').addEventListener('click',e=>{
    if(doc.classList.contains('drawer')&&e.target.closest('a'))drawer(false)
  })
  document.addEventListener('keydown',e=>{
    if(document.querySelector('dialog[open]'))return
    if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k'){e.preventDefault();id('find').click()}
    if(e.key==='Escape'&&doc.classList.contains('drawer'))drawer(false)
  })
  const search=id('query-history'),lookup=id('lookup'),hist=id('recent')
  const fmt=new Intl.DateTimeFormat('ru-RU',{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'})
  const states={running:'Идёт разбор',queued:'В очереди',failed:'Разбор прерван',confirmed:'Подтверждено',probable:'Гипотеза',unresolved:'Причина не установлена'}
  let timer,records=[],revision=0
  function historyList(all){
    const box=all?id('lookup-list'):hist.querySelector('div')
    const active=box.querySelector(':focus')?.href
    box.replaceChildren()
    let day
    for(const {job,item} of records){
      if(!item&&item!==undefined)continue
      const {project,complaint,trace_id,status}=item?.report||{}
      const code=job.example||trace_id
      const name=complaint||(code&&code.length>24?'Трейс '+code.slice(0,8)+'…'+code.slice(-6):code)||states[item?.status]||'Разбор '+job.id.slice(0,8)
      const state=states[status||item?.status]||'Нет связи'
      const at=new Date(job.at)
      if(Number.isNaN(at.getTime()))continue
      if(all&&![name,project,job.project,job.id,job.example,trace_id,state].join(' ').toLowerCase().includes(search.value.toLowerCase().trim()))continue
      if(!all&&day!==at.toDateString()){
        day=at.toDateString()
        const heading=document.createElement('p')
        heading.className='rail-time'
        heading.textContent=day===new Date().toDateString()?'Сегодня':at.toLocaleDateString('ru-RU',{day:'numeric',month:'long'})
        box.append(heading)
      }
      const entry=document.createElement('a')
      entry.href=item?.report?'/analyses/'+job.id+'/report.html':'/#'+job.id
      entry.className='rail-row'
      const text=document.createElement('span')
      text.className='rail-copy';text.textContent=name
      entry.append(text)
      const meta=document.createElement('small')
      const short=job.example?.split('/').pop()
      const fields=all?[project||job.project,job.example,state,fmt.format(at)]:[complaint&&short?.length<=10?short:null,state]
      meta.textContent=fields.filter(Boolean).join(' / ')
      entry.append(meta)
      if(location.pathname.includes(job.id)||location.hash==='#'+job.id)entry.setAttribute('aria-current','page')
      entry.title=name
      box.append(entry)
      if(active===entry.href)entry.focus({preventScroll:true})
    }
    if(!all)hist.hidden=!box.childElementCount
    else if(!box.childElementCount)box.textContent=records.length?'Ничего не найдено':'В этом браузере пока нет разборов.'
  }
  async function refresh(){
    const current=++revision
    clearTimeout(timer)
    const jobs=stored().slice(0,lookup.open?32:10)
    const values=await Promise.all(jobs.map(job=>getStatus(job.id).catch(()=>undefined)))
    if(current!==revision)return
    records=jobs.map((job,i)=>({job,item:values[i]}))
    historyList(false)
    if(lookup.open)historyList(true)
    if(values.some(v=>['running','queued'].includes(v?.status)))timer=setTimeout(refresh,3000)
  }
  id('find').onclick=()=>{
    if(doc.classList.contains('drawer'))drawer(false)
    search.value='';historyList(true);lookup.showModal();search.focus();refresh()
  }
  search.oninput=()=>historyList(true)
  search.onkeydown=e=>{
    if(e.key==='Escape'){e.preventDefault();lookup.close()}
    if(e.key==='Enter')id('lookup-list').querySelector('a')?.click()
  }
  lookup.addEventListener('click',e=>{if(e.target.closest('a'))lookup.close()})
  window.addEventListener('storage',e=>{if(e.key==='analyses')refresh()})
  window.addEventListener('pageshow',()=>refresh())
  return {icon,online,read,save,valid,stored,getStatus,drawer,refresh}
})()
