(function(){
  'use strict';

  /* Valencia clock */
  var clocks=[].slice.call(document.querySelectorAll('[data-clock]'));
  function tick(){
    var t;
    try{t=new Intl.DateTimeFormat('en-GB',{hour:'2-digit',minute:'2-digit',timeZone:'Europe/Madrid'}).format(new Date())}catch(e){t=''}
    clocks.forEach(function(c){c.textContent=t});
  }
  tick();setInterval(tick,15000);
  var y=document.querySelector('[data-year]');if(y)y.textContent=new Date().getFullYear();

  /* Light event counting (GoatCounter, no cookies). Safe if the script is blocked. */
  function track(name){try{if(window.goatcounter&&window.goatcounter.count)window.goatcounter.count({path:name,title:name,event:true});}catch(e){}}
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;
    var h=a.getAttribute('href')||'';
    if(h.indexOf('mailto:')===0)track('click-email');
    else if(h==='#generator')track('click-see-what-im-building');
    else if(/^https?:/.test(h)&&h.indexOf(location.host)<0)track('out-'+h.replace(/^https?:\/\//,'').split('/')[0]);
  });
  /* Rows open into cases */
  var rows=[].slice.call(document.querySelectorAll('.row'));
  function setOpen(r,open){
    r.classList.toggle('open',open);
    var b=r.querySelector('.row-btn');if(b)b.setAttribute('aria-expanded',open?'true':'false');
  }
  rows.forEach(function(r){
    var b=r.querySelector('.row-btn');
    b.addEventListener('click',function(){
      var open=!r.classList.contains('open');
      setOpen(r,open);
      if(open)track('open-'+r.id);
      if(open&&history.replaceState)history.replaceState(null,'','#'+r.id);
    });
  });
  function fromHash(){
    var id=location.hash.slice(1);if(!id)return;
    var r=document.getElementById(id);
    if(r&&r.classList.contains('row')){setOpen(r,true);setTimeout(function(){r.scrollIntoView({block:'start'})},60)}
  }
  window.addEventListener('hashchange',fromHash);fromHash();

  /* Binder tabs follow the page you are on */
  var tabs=[].slice.call(document.querySelectorAll('.tabs a'));
  var map={};tabs.forEach(function(a){map[a.getAttribute('href').slice(1)]=a});
  if('IntersectionObserver' in window){
    var ids=['hero','now','brands','products','delivery','campaigns','contact'];
    var io=new IntersectionObserver(function(es){
      es.forEach(function(e){
        if(!e.isIntersecting)return;
        var id=e.target.id==='hero'?'now':e.target.id;
        tabs.forEach(function(a){a.removeAttribute('aria-current')});
        if(map[id])map[id].setAttribute('aria-current','true');
      });
    },{rootMargin:'-45% 0px -50% 0px'});
    ids.forEach(function(i){var el=document.getElementById(i);if(el)io.observe(el)});
  }

  /* Generator concept preview (La Vidalencia palette) */
  var gen=document.querySelector('[data-gen]');
  if(gen){
    var card=gen.querySelector('[data-card]'),hd=gen.querySelector('[data-hd]'),inp=gen.querySelector('#g-text');
    var cols={naranja:['#FF5F1F','#101B3A'],tinta:['#101B3A','#F4F5F0'],sol:['#FFC21A','#101B3A'],mar:['#2447FF','#FFFFFF'],cal:['#F4F5F0','#101B3A']};
    function paint(){
      var c=gen.querySelector('input[name=g-col]:checked').value,f=gen.querySelector('input[name=g-fmt]:checked').value;
      card.style.setProperty('--cb',cols[c][0]);card.style.setProperty('--cf',cols[c][1]);
      card.setAttribute('data-fmt',f);
      hd.textContent=inp.value.trim()||'Your headline here';
    }
    gen.addEventListener('input',paint);gen.addEventListener('change',paint);paint();
  }
})();
