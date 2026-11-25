(function(){
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var nav=document.getElementById('nav');
  function onScroll(){nav.classList.toggle('solid',window.scrollY>40)}
  onScroll();window.addEventListener('scroll',onScroll,{passive:true});

  // reveal on view
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.08});
  document.querySelectorAll('.reveal,.gantt').forEach(function(el){io.observe(el)});

  // method stages: highlight the one nearest the middle of the viewport
  var stages=[].slice.call(document.querySelectorAll('.stage'));
  if(stages.length){
    var so=new IntersectionObserver(function(es){es.forEach(function(e){e.target.classList.toggle('on',e.isIntersecting)})},{rootMargin:'-42% 0px -42% 0px'});
    stages.forEach(function(s){so.observe(s)});
  }

  // gentle parallax on hero photos
  if(!reduce){
    var px=[].slice.call(document.querySelectorAll('.px')),tick=false;
    function par(){tick=false;var y=window.scrollY;if(y>900)return;px.forEach(function(el){el.style.transform='translate3d(0,'+(y*parseFloat(el.dataset.speed)*-10)+'px,0)'})}
    window.addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(par)}},{passive:true});
  }
  var yr=document.getElementById('yr');if(yr)yr.textContent=new Date().getFullYear();
})();

;(function(){
  var r=document.querySelector('.range'); if(!r) return;
  var track=r.querySelector('.range-track'), bar=r.querySelector('.range-bar i');
  var mq=window.matchMedia('(max-width:900px),(prefers-reduced-motion:reduce)');
  var dist=0;
  function size(){
    if(mq.matches){r.style.height='';track.style.transform='';return}
    dist=Math.max(0,track.scrollWidth-window.innerWidth+parseFloat(getComputedStyle(track).paddingInline)||0);
    r.style.height=(window.innerHeight+dist)+'px';tick();
  }
  function tick(){
    if(mq.matches||!dist) return;
    var p=Math.min(1,Math.max(0,-r.getBoundingClientRect().top/dist));
    track.style.transform='translate3d('+(-p*dist)+'px,0,0)';
    bar.style.transform='scaleX('+p+')';
  }
  window.addEventListener('scroll',tick,{passive:true});
  window.addEventListener('resize',size);window.addEventListener('load',size);size();
  document.querySelectorAll('[data-rail]').forEach(function(rl){
    var ctl=rl.previousElementSibling;
    if(ctl) ctl.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;rl.scrollBy({left:b.dataset.dir*rl.clientWidth*.9,behavior:'smooth'})});
  });
})();
