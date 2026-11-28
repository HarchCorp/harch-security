# -*- coding: utf-8 -*-
"""Harch Security v2 — client behavior: nav, reveal, search."""

JS = r"""
(function(){
"use strict";
var header=document.querySelector('.hd');
if(header){
  var onScroll=function(){header.classList.toggle('scrolled',window.scrollY>8)};
  window.addEventListener('scroll',onScroll,{passive:true});onScroll();
}
var burger=document.querySelector('.burger');
var mob=document.querySelector('.mob');
if(burger&&mob){
  burger.addEventListener('click',function(){
    var open=mob.classList.toggle('open');
    burger.setAttribute('aria-expanded',open?'true':'false');
    document.body.style.overflow=open?'hidden':'';
  });
}
var tops=document.querySelectorAll('.hd nav.main button.top');
tops.forEach(function(b){
  b.addEventListener('click',function(e){
    var li=b.closest('div');
    var open=li.classList.contains('open');
    tops.forEach(function(o){o.closest('div').classList.remove('open');o.setAttribute('aria-expanded','false')});
    if(!open){li.classList.add('open');b.setAttribute('aria-expanded','true')}
    else{li.classList.remove('open');b.setAttribute('aria-expanded','false')}
  });
  document.addEventListener('click',function(e){
    if(!e.target.closest('.hd nav.main')){b.closest('div').classList.remove('open');b.setAttribute('aria-expanded','false')}
  });
  document.addEventListener('keydown',function(e){
    if(e.key==='Escape'){b.closest('div').classList.remove('open');b.setAttribute('aria-expanded','false')}
  });
});
if('IntersectionObserver' in window){
  var io=new IntersectionObserver(function(es){
    es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}});
  },{threshold:.08});
  document.querySelectorAll('.rv').forEach(function(el){io.observe(el)});
}else{
  document.querySelectorAll('.rv').forEach(function(el){el.classList.add('in')});
}
var box=document.getElementById('searchInput');
var out=document.getElementById('searchResults');
if(box&&out){
  var IDX=null;
  var esc=function(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
  fetch('/assets/js/search-index.json').then(function(r){return r.json()}).then(function(j){IDX=j;box.disabled=false;search()}).catch(function(){out.textContent=box.dataset.err});
  function norm(s){return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'')}
  function search(){
    if(!IDX){return}
    var q=norm(box.value.trim());
    var lang=document.documentElement.lang||'en';
    var rows=IDX.filter(function(r){return r.l===lang});
    if(q){
      rows=rows.map(function(r){
        var nT=norm(r.t).indexOf(q), nD=norm(r.d+' '+(r.k||'')).indexOf(q);
        if(nT<0&&nD<0){return null}
        r._r=(nT<0?100:nT)+(nD<0?200:nD);
        return r;
      }).filter(function(r){return r}).sort(function(a,b){return a._r-b._r}).slice(0,30);
    }else{
      rows=rows.slice(0,12);
    }
    if(!rows.length){out.innerHTML='<li><a href="#">'+esc(box.dataset.no)+'</a></li>';return}
    out.innerHTML=rows.map(function(r){
      return '<li><a href="'+r.u+'"><b>'+esc(r.t)+'</b><span>'+esc(r.d)+'</span></a></li>';
    }).join('');
  }
  box.addEventListener('input',search);
}
})();
"""
