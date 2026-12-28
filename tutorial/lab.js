const rows = __ROWS__
function processList(input, mode, saved) {
  return input.map(([event,name,email]) => {
    if (!email.trim()) return '주소 확인'
    const key=JSON.stringify(mode==='event' ? [event,email] : [mode==='email'?email:name])
    if(saved.has(key)) return '건너뜀'
    saved.add(key)
    return '초안 생성'
  })
}
const count = (result,status) => result.filter(s=>s===status).length
const saved=new Set()
let runs=0
const rule=document.querySelector('#rule')
function td(row,text,style=''){
  const cell=row.insertCell()
  cell.textContent=text
  cell.className=style
}
function show(run=false) {
  const table=document.querySelector('#sample')
  table.replaceChildren()
  if(!run){saved.clear();runs=0}
  const result=run?processList(rows,rule.value,saved):[]
  if(run) runs++
  rows.forEach(([event,name,email],i)=>{
    const row=table.insertRow()
    for(const v of [event,name,email||'빈칸'])td(row,v)
    const status=result[i]
    td(row,status||'—',status==='초안 생성'?'ok':status?'warn':'')
  })
  document.querySelector('#summary').textContent=run?
    runs+'회차 · 새 초안 '+count(result,'초안 생성')+'개 · 누적 '+saved.size+'개 · 건너뜀 '+count(result,'건너뜀')+'건 · 주소 확인 '+count(result,'주소 확인')+'건':
    '어떤 행이 사라질지 예상한 뒤 실행해 보세요. 기준을 바꾸면 처음부터 시작합니다.'
  document.querySelector('#run').textContent=run?'같은 명단 다시 실행':'초안 만들기'
}
rule.onchange=()=>show()
document.querySelector('#run').onclick=()=>show(true)
document.querySelector('#reset').onclick=()=>show()
show()
function test(fixed){
  const tests=[
    ['같은 행사에 재신청',[rows[0],rows[2]],1],
    ['다른 행사에도 신청',[rows[0],rows[3]],2],
    ['주소가 비어 있음',[rows[4]],0],
    ['같은 명단 다시 실행',rows,0]
  ]
  const table=document.querySelector('#test-results')
  table.replaceChildren()
  let passed=0
  tests.forEach(([name,input,expected],i)=>{
    const history=new Set()
    if(i===3) processList(rows,'event',history)
    const result=processList(input,'event',fixed?history:new Set())
    const actual=count(result,'초안 생성')
    const ok=actual===expected && (i!==2||count(result,'주소 확인')===1)
    if(ok)passed++
    const row=table.insertRow()
    td(row,name);td(row,expected+'개');td(row,actual+'개');td(row,ok?'통과':'실패',ok?'ok':'warn')
  })
  document.querySelector('#verdict').textContent=(fixed?'수정 후':'수정 전')+' · '+passed+'/4 통과. '+(fixed?'처리 기록이 남아 다시 실행해도 추가 초안이 없습니다.':'이전 처리 기록을 잊어 초안이 3개 더 생겼습니다.')
}
document.querySelector('#before').onclick=()=>test(false)
document.querySelector('#after').onclick=()=>test(true)
test(false)
for(const q of document.querySelectorAll('blockquote')){
  const btn=document.createElement('button'), content=q.querySelector('p')
  btn.textContent='요청문 복사'
  btn.onclick=async()=>{
    try{await navigator.clipboard.writeText(content.innerText);btn.textContent='복사했습니다'}
    catch{
      const r=document.createRange()
      r.selectNodeContents(content)
      const s=getSelection();s.removeAllRanges();s.addRange(r)
      btn.textContent='선택한 문장을 복사하세요'
    }
    setTimeout(()=>btn.textContent='요청문 복사',2400)
  }
  q.append(btn)
}
// Keep links to the former inline exercises working from the appendix.
function openAppendix(){
  const target=document.getElementById(location.hash.slice(1))
  const fold=target?.closest('#extra details')
  if(fold){
    fold.open=true
    requestAnimationFrame(()=>target.scrollIntoView())
  }
}
addEventListener('hashchange',openAppendix)
addEventListener('load',openAppendix)
const sections=[...document.querySelectorAll('main section')]
const links=[...document.querySelectorAll('nav a')]
function update(){
  const max=document.documentElement.scrollHeight-innerHeight
  const current=document.getElementById('extra').getBoundingClientRect().top<160?-1:sections.filter(s=>s.getBoundingClientRect().top<160).length-1
  links.forEach((l,i)=>i===current?l.setAttribute('aria-current','location'):l.removeAttribute('aria-current'))
  document.querySelector('#progress').style.width=100*scrollY/Math.max(1,max)+'%'
}
addEventListener('scroll',update,{passive:true})
addEventListener('resize',update)
update()

// Fixed 1 PB example, with equally sized jobs and no queue or retry overhead.
const parallelism=document.querySelector('#parallelism')
const speed=document.querySelector('#speed')
function durationText(hours){
  const minutes=Math.round(hours*60)
  if(minutes>=1440) return Math.floor(Math.round(hours)/24)+"일 "+Math.round(hours)%24+"시간"
  return Math.floor(minutes/60)+'시간 '+minutes%60+'분'
}
function estimate(){
  const tasks=Number(parallelism.value), rate=Number(speed.value)
  const hours=1e9/rate/3600
  const table=document.querySelector('#estimate')
  table.replaceChildren()
  const usd=new Intl.NumberFormat('en-US',{style:'currency',currency:'USD',maximumFractionDigits:0,minimumFractionDigits:0})
  for(const [name,n,price] of [
    ['EC2 한 대',1,0.192],
    ['Fargate 온디맨드',tasks,4*0.04656+8*0.00511],
    ['Fargate Spot',tasks,4*0.013968+8*0.001533]
  ]){
    const row=table.insertRow()
    td(row,name)
    td(row,durationText(hours/n))
    td(row,usd.format(hours*price),name==='Fargate Spot'?'ok':'')
  }
  document.querySelector('#required').textContent='Fargate 동시 실행에 필요한 용량은 '+(4*tasks).toLocaleString('ko-KR')+' vCPU, 합계 처리량은 '+(tasks*rate/1000)+' GB/s입니다.'
}
parallelism.onchange=speed.onchange=estimate
document.querySelector('#baseline').onclick=()=>{
  parallelism.value='2000'
  speed.value='50'
  estimate()
}
estimate()
