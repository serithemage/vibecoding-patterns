(() => {
  // Keep the clock inside each slide's viewBox so it scales in fullscreen.
  const clocks = Array.from(document.querySelectorAll('.bespoke-marp-slide section'), section => {
    const clock = document.createElement('time')
    clock.className = 'slide-clock'
    clock.setAttribute('aria-label', '현재 시각')
    section.append(clock)
    return clock
  })
  let minuteTimer
  function updateClocks() {
    clearTimeout(minuteTimer)
    const now = new Date()
    const localTime = [now.getHours(), now.getMinutes()]
      .map(value => String(value).padStart(2, '0')).join(':')
    for (const clock of clocks) clock.textContent = localTime
    minuteTimer = setTimeout(updateClocks, 60000 - now.getTime() % 60000)
  }
  updateClocks()
  document.addEventListener('visibilitychange', updateClocks)
  window.addEventListener('pageshow', updateClocks)

  const reduce = matchMedia('(prefers-reduced-motion: reduce)')
  let previous
  // Both SVGs share the same model order. Interpolate in chart coordinates
  // so every measured point stays at its release date while the y-axis changes.
  const charts = [...document.querySelectorAll('section.metr .drawing')]
  const attrs = ['cy','y','height','transform','opacity','d','points','y1','y2']
  const tracks = []
  if (charts.length === 2) {
    const [log, linear] = charts.map(svg => [...svg.querySelectorAll('*')])
    log.forEach((node,i) => {
      for (const key of attrs) {
        const a = node.getAttribute(key), b = linear[i].getAttribute(key)
        if (!a || a === b) continue
        const number = /-?\d+(?:\.\d+)?/g
        const start = a.match(number).map(Number)
        const delta = b.match(number).map((value,j) => Number(value) - start[j])
        tracks.push((index,t) => {
          let j = 0
          const progress = key !== 'opacity' ? t :
            a === '1' ? Math.min(1, t * 2) : Math.max(0, t * 2 - 1)
          const value = progress === 0 ? a : progress === 1 ? b : a.replace(number, () =>
            (start[j] + delta[j++] * progress).toFixed(2))
          const element = index ? linear[i] : node
          element.setAttribute(key,value)
        })
      }
    })
  }
  let frame, position
  function moveChart(current, fromChart, replay = false) {
    cancelAnimationFrame(frame)
    const target = charts.indexOf(current)
    const start = replay ? 1 - target : fromChart ? position : target
    const begin = performance.now()
    function render(now) {
      const u = start === target ? 1 : Math.min(1, Math.max(0, (now-begin)/1900))
      position = u === 1 ? target : start + (target-start)*u*u*(3-2*u)
      tracks.forEach(draw => draw(target,position))
      if (u < 1) frame = requestAnimationFrame(render)
    }
    render(begin)
  }
  // Adapt the graphic-recording pen to inline SVG. Each pen lift starts
  // a new stroke. Only the stroke at the tip changes during a frame.
  const recordings = new WeakMap()
  let activeDrawing
  let stopCycles
  function startCycles(svg) {
    const cycles = recordings.get(svg).cycles
    if (!cycles.length) return
    const dots = cycles.map(({color}) => {
      const dot=document.createElementNS(svg.namespaceURI,'circle')
      dot.setAttribute('r',10)
      dot.setAttribute('stroke','#fffaf0')
      dot.setAttribute('stroke-width',3)
      dot.setAttribute('fill',color)
      svg.append(dot)
      return dot
    })
    const start=performance.now()
    function advance(now) {
      cycles.forEach(({path,length,period},i)=>{
        const p=path.getPointAtLength(length*((now-start)%period)/period)
        dots[i].setAttribute('cx',p.x)
        dots[i].setAttribute('cy',p.y)
      })
      frame=requestAnimationFrame(advance)
    }
    stopCycles=()=>{
      cancelAnimationFrame(frame)
      dots.forEach(dot=>dot.remove())
      stopCycles=null
    }
    advance(start)
  }
  function prepare(svg) {
    if (recordings.has(svg)) return recordings.get(svg)
    let seed = 1618, time = 0
    function random() { seed = seed * 16807 % 2147483647; return seed / 2147483647 }
    const cycles=[]
    const marks = Array.from(svg.children, el => {
      time += Number(el.dataset.wait || 0)
      const start = time
      if (el.localName === 'text') {
        time += 230
        return {el, start, ms:160}
      }
      const length = el.getTotalLength()
      if (el.dataset.period) {
        cycles.push({path:el.cloneNode(),length,period:Number(el.dataset.period),color:el.getAttribute('stroke')})
      }
      const count = Math.max(2,Math.ceil(length/1.7))
      const phase = random()*6
      const thickness = Number(el.getAttribute('stroke-width'))*(.88+.22*random())
      const drift = Math.min(1,length/40)
      const points = []
      for (let j=0; j<=count; j++) {
        const t = j/count, s = t*length
        const p = el.getPointAtLength(s)
        const x = p.x + drift*(.7*Math.sin(s/9+phase)+.28*Math.sin(s/3+phase))
        const y = p.y + drift*(.84*Math.cos(s/12+phase)+.26*Math.cos(s/4+phase))
        const pressure = (.82+.19*Math.sin(s/26+phase)+.09*random()) *
                         (.56+.44*Math.min(1,t*8,(1-t)*9))
        points.push({x,y,r:thickness*pressure/2})
      }
      // Convert the pressure samples to the two edges of a single ink stroke.
      const left=[], right=[]
      for (let i=0; i<=count; i++) {
        const a=points[Math.max(0,i-1)], b=points[Math.min(count,i+1)]
        const {x,y,r}=points[i]
        const angle=Math.atan2(b.y-a.y,b.x-a.x)
        const dx=Math.sin(angle)*r, dy=Math.cos(angle)*r
        left.push((x-dx).toFixed(1)+','+(y+dy).toFixed(1))
        right.unshift((x+dx).toFixed(1)+','+(y-dy).toFixed(1))
      }
      const ms=(36+length*.85)*(.86+random()*.26)
      time+=ms+24
      el.setAttribute('fill',el.getAttribute('stroke'))
      el.setAttribute('stroke-width',.55)
      return {el,start,ms,trace(t) {
        const n = 1 + Math.round((t-.065*Math.sin(2*Math.PI*t))*count)
        el.setAttribute('d','M'+left.slice(0,n).join(' ')+'L'+right.slice(-n).join(' ')+'Z')
      }}
    })
    const recording={marks,time,cycles}
    recordings.set(svg,recording)
    return recording
  }
  function complete() {
    stopCycles?.()
    if (!activeDrawing) return
    cancelAnimationFrame(frame)
    for (const mark of activeDrawing.marks) {
      mark.trace?.(1)
      mark.el.style.opacity=1
    }
    activeDrawing=null
  }
  function sketch(svg, animate=true) {
    complete()
    const recording = prepare(svg)
    activeDrawing=recording
    if (!animate) return complete()
    const {marks,time}=recording
    for (const {el} of marks) el.style.opacity=0
    const begin=performance.now(), speed=Math.max(1,time/8200)
    let index=0
    function draw(now) {
      const elapsed=(now-begin)*speed
      while (index<marks.length) {
        const mark=marks[index]
        if (elapsed<mark.start) break
        const t=Math.min(1,(elapsed-mark.start)/mark.ms)
        mark.el.style.opacity=mark.trace ? 1 : t
        mark.trace?.(t)
        if (t<1) break
        index++
      }
      if (index<marks.length) frame=requestAnimationFrame(draw)
      else {
        activeDrawing=null
        startCycles(svg)
      }
    }
    frame=requestAnimationFrame(draw)
  }
  window.addEventListener('beforeprint',complete)
  function play(slide) {
    if (!slide.classList.contains('bespoke-marp-active') || previous === slide) return
    const chart = slide.querySelector('section.metr .drawing')
    const fromChart = previous?.querySelector('section.metr .drawing')
    const navigating = !!previous
    complete()
    previous = slide
    cancelAnimationFrame(frame)
    if (fromChart) {
      const index = charts.indexOf(fromChart)
      tracks.forEach(draw => draw(index,index))
    }
    if (chart) {
      moveChart(chart, fromChart)
      return
    }
    const art = slide.querySelector('[data-sketch]')
    // Keep the initial frame still with reduced motion. Explicit navigation
    // and replay are presenter-controlled, just like the METR transition.
    if (art) sketch(art, navigating || !reduce.matches)
  }
  document.addEventListener('keydown', event => {
    if (event.metaKey || event.ctrlKey || event.altKey || event.repeat ||
        event.target.isContentEditable || event.target.matches('input,textarea')) return
    const slide=document.querySelector('.bespoke-marp-active')
    const chart=slide?.querySelector('section.metr .drawing')
    const art=slide?.querySelector('[data-sketch]')
    const key=event.code
    if (key==='KeyR' && (chart || art)) {
      if (chart) moveChart(chart,null,true)
      else sketch(art)
    } else if (key==='KeyS' && art) complete()
    else return
    event.preventDefault()
    event.stopImmediatePropagation()
  }, true)
  const observer = new MutationObserver(records => {
    new Set(records.map(record => record.target)).forEach(play)
  })
  document.querySelectorAll('.bespoke-marp-slide').forEach(slide => {
    observer.observe(slide,{attributes:true,attributeFilter:['class']})
    play(slide)
  })
})()
