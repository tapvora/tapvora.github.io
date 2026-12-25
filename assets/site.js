(function(){
"use strict";
var d=document,w=window,root=d.documentElement;
var still=matchMedia("(prefers-reduced-motion: reduce)").matches;
function $(s,r){return (r||d).querySelector(s)}function $$(s,r){return [].slice.call((r||d).querySelectorAll(s))}
function clamp(v,a,b){return v<a?a:v>b?b:v}

/* header + menu */
var top=$("#top"),burger=$(".burger"),nav=$("#nav");
function menu(o){top.classList.toggle("open",o);burger.setAttribute("aria-expanded",o);d.body.style.overflow=o?"hidden":""}
burger.addEventListener("click",function(){menu(!top.classList.contains("open"))});
d.addEventListener("keydown",function(e){if(e.key==="Escape"&&top.classList.contains("open")){menu(false);burger.focus()}});
matchMedia("(min-width:941px)").addEventListener("change",function(){menu(false)});

/* language: remember the choice (same key as /studio/) */
$$("[data-lang]").forEach(function(a){a.addEventListener("click",function(){try{localStorage.setItem("lang",a.dataset.lang)}catch(e){}})});
try{var s=localStorage.getItem("lang");if(location.pathname==="/"&&(s==="ru"||s==="en")&&d.referrer.indexOf(location.origin)!==0)location.replace("/"+s+"/"+location.hash)}catch(e){}

/* reveal, with a short stagger between siblings */
var rs=$$("[data-r]");
if("IntersectionObserver" in w){
  rs.forEach(function(el){var i=0,p=el;while((p=p.previousElementSibling))if(p.hasAttribute("data-r"))i++;el.style.setProperty("--d",Math.min(i,5)*70+"ms")});
  var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.target.classList.contains("bx"))x.target.classList.toggle("in",x.isIntersecting||x.boundingClientRect.top<0);else if(x.isIntersecting){x.target.classList.add("in");io.unobserve(x.target)}})},{rootMargin:"0px 0px -8% 0px"});
  rs.forEach(function(el){io.observe(el)});
}else rs.forEach(function(el){el.classList.add("in")});

/* scroll-linked motion: one passive listener, one frame */
var worlds=$$(".stack .world"),steps=$(".steps"),lis=steps?$$("li",steps):[],tick=false,sy=0;
function frame(){
  tick=false;sy=w.scrollY;var vh=w.innerHeight;
  top.classList.toggle("on",sy>24);
  if(steps){var r=steps.getBoundingClientRect(),v=matchMedia("(max-width:900px)").matches,p=clamp((vh*.72-r.top)/(v?r.height:vh*.42),0,1);if(still)p=1;steps.style.setProperty("--sp",p);lis.forEach(function(l,i){l.classList.toggle("hit",p>=(i/lis.length)*.98+.01)})}
  if(still)return;
  var rects=worlds.map(function(x){return x.getBoundingClientRect()});
  worlds.forEach(function(x,i){var b=rects[i];if(b.bottom<-50||b.top>vh+50)return;
    var a=$(".art",x);if(a)a.style.setProperty("--py",clamp((b.top+b.height/2-vh/2)/vh,-1,1)*-4.5+"%");
    var n=rects[i+1];if(n){var c=clamp((b.top+b.height-n.top)/b.height,0,1);x.style.setProperty("--sc",(1-c*.05).toFixed(4))}});
}
function req(){if(!tick){tick=true;requestAnimationFrame(frame)}}
w.addEventListener("scroll",req,{passive:true});w.addEventListener("resize",req);frame();

/* the living planet */
var cv=$("#planet");
if(cv&&w.TapvoraPlanet){
  var boot=function(){
    var P=TapvoraPlanet(cv);if(P)P.ready(function(){run(P)});
  };
  var run=function(P){
    var mx=0,my=0,tx=0,ty=0,vis=true,t0=performance.now()-3100,last=0,q=1,acc=0,n=0,off=false;
    var sc=function(){return clamp(w.scrollY/Math.max(1,cv.clientHeight),0,1)};
    P.draw(3.1,0,0,0);cv.classList.add("on");
    w.addEventListener("resize",function(){P.size();P.draw((performance.now()-t0)/1000,mx,my,sc())});
    if(still)return;
    if(matchMedia("(hover:hover)").matches)w.addEventListener("pointermove",function(e){tx=(e.clientX/w.innerWidth-.5)*2;ty=(e.clientY/w.innerHeight-.5)*-2},{passive:true});
    if("IntersectionObserver" in w)new IntersectionObserver(function(e){var was=vis;vis=e[0].isIntersecting;if(vis&&!was&&!off){last=0;requestAnimationFrame(loop)}}).observe(cv);
    d.addEventListener("visibilitychange",function(){last=0});
    cv.addEventListener("webglcontextlost",function(e){e.preventDefault();off=true;cv.classList.remove("on")});
    function loop(now){
      if(!vis||off)return;
      if(last){var dt=now-last;if(dt<400){acc+=dt;n++}
        /* adapt to the device: lower resolution first, then hold a still frame */
        if(n===40){var m=acc/n;acc=0;n=0;if(m>30){if(q>.45){q-=.2;P.quality(q)}else if(m>70){off=true;return}}}}
      last=now;mx+=(tx-mx)*.045;my+=(ty-my)*.045;
      P.draw((now-t0)/1000,mx,my,sc());requestAnimationFrame(loop);
    }
    requestAnimationFrame(loop);
  };
  var idle=function(){(w.requestIdleCallback||function(f){setTimeout(f,150)})(boot,{timeout:1500})};
  if(d.readyState==="complete")idle();else w.addEventListener("load",idle);
}

/* games: search + filters */
var q=$("#q");
if(q){
  var f={genre:"",status:""},cards=$$(".gcard");
  var run=function(){var v=q.value.trim().toLowerCase().replace(/['ʻʼ`’]/g,"'"),n=0;cards.forEach(function(c){var ok=(!v||c.dataset.title.replace(/[ʻʼ]/g,"'").indexOf(v)>-1)&&(!f.genre||c.dataset.genre===f.genre)&&(!f.status||c.dataset.status===f.status);c.hidden=!ok;if(ok)n++});$("#none").hidden=n>0};
  q.addEventListener("input",run);
  $$(".seg").forEach(function(g){g.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;f[g.dataset.f]=b.dataset.v;$$("button",g).forEach(function(x){x.setAttribute("aria-pressed",x===b)});run()})});
}

/* gameplay clips: play only while visible; stay paused for reduced motion, data saver or after the visitor's pause */
(function(){var vs=$$("video[data-v]");if(!vs.length)return;var con=navigator.connection||{},still=w.matchMedia("(prefers-reduced-motion:reduce)").matches||con.saveData||!("IntersectionObserver" in w);
  function st(v){v.nextElementSibling.setAttribute("aria-pressed",v.paused)}
  function go(v){var p=v.play();if(p)p.catch(function(){st(v)})}
  vs.forEach(function(v){v.held=still;["play","pause"].forEach(function(n){v.addEventListener(n,function(){st(v)})});st(v);
    v.nextElementSibling.addEventListener("click",function(){v.held=!v.paused;v.paused?go(v):v.pause()})});
  if(!still){var o=new IntersectionObserver(function(es){es.forEach(function(x){var v=x.target;if(!x.isIntersecting)v.pause();else if(!v.held)go(v)})},{threshold:.25});vs.forEach(function(v){o.observe(v)})}})();
/* copy + share */
function copy(text,btn){var b=$("b",btn),old=b.textContent;function ok(){b.textContent=btn.dataset.done;setTimeout(function(){b.textContent=old},1800)}
  if(navigator.clipboard)navigator.clipboard.writeText(text).then(ok,function(){});
  else{var a=d.createElement("textarea");a.value=text;d.body.appendChild(a);a.select();try{d.execCommand("copy");ok()}catch(e){}a.remove()}}
$$("[data-share]").forEach(function(b){b.addEventListener("click",function(){
  var can=$('link[rel="canonical"]'),u=can?can.href:location.href,k=b.dataset.share;if(k==="copy")return copy(u,b);
  var U=encodeURIComponent(u),t=encodeURIComponent(d.title);
  w.open({li:"https://www.linkedin.com/sharing/share-offsite/?url="+U,tg:"https://t.me/share/url?url="+U+"&text="+t,x:"https://twitter.com/intent/tweet?url="+U+"&text="+t,fb:"https://www.facebook.com/sharer/sharer.php?u="+U}[k],"_blank","noopener")})});

/* contact brief → a ready Telegram message */
var form=$("#brief");
if(form){
  $$(".opt",form).forEach(function(o){o.addEventListener("click",function(){o.setAttribute("aria-pressed",o.getAttribute("aria-pressed")!=="true")})});
  var msg=function(){var x=form.dataset,o=$$('.opt[aria-pressed="true"]',form).map(function(b){return b.textContent}),a=$("#ft").value.trim(),t=$("#fd").value.trim(),m=[x.hi];
    if(o.length)m.push(x.need+": "+o.join(", "));if(a)m.push(x.task+": "+a);if(t)m.push(x.time+": "+t);return m.join("\n")};
  form.addEventListener("submit",function(e){e.preventDefault();w.open(form.dataset.to+"?text="+encodeURIComponent(msg()),"_blank","noopener")});
  $("#cpm").addEventListener("click",function(){copy(msg(),this)});
}
})();
