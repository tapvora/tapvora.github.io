(function(){
"use strict";
var T={
uz:{
title:"Tapvora Studio | Sayt, Telegram bot va ilova yaratish",
desc:"Tapvora Studio: veb-sayt, Telegram bot, mobil ilova va Google Play'ga joylash. Narx va muddat oldindan aytiladi.",
contact:"Bog'lanish",h1a:"Veb-sayt, bot va ilova:",h1b:"tez va qulay narxda",
heroP:"Mobil o'yinlar yaratishdagi tajribamizni endi sizning biznesingiz uchun qo'llaymiz. Narx aniq, muddat belgilangan, natija esa ko'z o'ngingizda.",
write:"Telegramda yozish",channel:"Kanalimiz",
servicesT:"Xizmatlar",servicesSub:"Narx ish hajmiga qarab, oldindan aytiladi.",
s1:"Veb-sayt: vizitka va landing",d1:"Mijoz jalb qiladigan tez va har qanday telefonga mos sahifa.",
s2:"Veb-ilova va admin panel",d2:"Buyurtma, mijoz va hisobotlar: barchasi bir joyda.",
s3:"Internet-do'kon va Click/Payme ulash",d3:"Mahsulot katalogi va onlayn to'lov bilan sotuvni bugunoq boshlang.",
s4:"Telegram bot",d4:"Buyurtma qabul qilish, savollarga javob berish va to'lovni avtomatlashtiring.",
s5:"Android ilovani Google Play'ga joylash",d5:"Hisob ochish, sozlash va tekshiruvlardan o'tkazishni biz o'z zimmamizga olamiz.",
s6:"Privacy policy va Play Store rasmlari",d6:"Do'kon sahifasi uchun maxfiylik siyosati va e'tiborni tortadigan rasmlar.",
s7:"Unity o'yin kodi",d7:"O'yin mexanikasi, reklama ulash va tezlikni oshirish.",
s8:"Flutter mobil ilova",d8:"Bitta kod asosida zamonaviy mobil ilova.",
s9:"Logo va brend rasmlari",d9:"Brendingizga xos, tez esda qoladigan ko'rinish.",
s10:"Instagram/Telegram uchun matn va kontent-reja",d10:"Doimiy va aniq maqsadli kontent uchun tayyor reja.",
s11:"CRM ulash",d11:"Mijozlar bazangizni kerakli tizimlarga ulab beramiz.",
whyT:"Nima uchun aynan Tapvora",
y1t:"Narx oldindan aniq",y1d:"Ishni boshlashdan avval narxni kelishib olamiz. Yashirin to'lovlar yo'q.",
y2t:"Muddat belgilangan",y2d:"Har bir bosqichni o'zingiz ko'rib, fikringizni bildirib borasiz.",
y3t:"Doimo aloqadamiz",y3d:"Telegramda tez javob va ochiq muloqot.",
howT:"Qanday ishlaymiz",howSub:"To'rt oddiy qadam.",
st1:"Vazifani yozasiz",sd1:"Telegramda 2-3 jumla bilan tushuntirib bering.",
st2:"Narx va muddatni aytamiz",sd2:"Bir kun ichida aniq taklif olasiz.",
st3:"Natijani bosqichma-bosqich ko'rasiz",sd3:"Har bosqichda sinab ko'rib, fikringizni aytasiz.",
st4:"Tayyor loyihani topshiramiz",sd4:"Mahsulot bilan birga kerakli yo'riqnomani ham beramiz.",
workT:"Ishlarimiz va o'yinlarimiz",workSub:"O'z mahsulotlarimiz: g'oyadan nashrgacha hammasini o'zimiz qilamiz.",
w1:"Mobil va brauzer o'yinlari.",w2:"Unity'da yaratilgan Android o'yin.",w2tag:"Hozir Google Play'ga chiqarishga tayyorlanmoqda",
ctaT:"Loyihangizni 2-3 jumlada yozib yuboring: bir kun ichida narx va muddat bilan javob beramiz."
},
ru:{
title:"Tapvora Studio — веб-сайт, бот и приложение: быстро и по честной цене",
desc:"Tapvora Studio: веб-сайты, Telegram-боты и мобильные приложения. Понятная цена, чёткие сроки и результат, который можно увидеть.",
contact:"Связаться",h1a:"Веб-сайт, бот и приложение:",h1b:"быстро и по честной цене",
heroP:"Мы делаем мобильные игры и теперь применяем этот опыт для вашего бизнеса: понятная цена, чёткие сроки и результат, который можно увидеть.",
write:"Написать в Telegram",channel:"Наш канал",
servicesT:"Услуги",servicesSub:"Цена зависит от объёма работы и называется заранее.",
s1:"Веб-сайт: визитка и лендинг",d1:"Быстрый адаптивный сайт, который привлекает клиентов.",
s2:"Веб-приложение и админ-панель",d2:"Заказы, клиенты и отчёты — в одном месте.",
s3:"Интернет-магазин и подключение Click/Payme",d3:"Каталог и онлайн-оплата: начните продавать уже сейчас.",
s4:"Telegram-бот",d4:"Автоматизируйте заказы, ответы на вопросы и оплату.",
s5:"Публикация Android-приложения в Google Play",d5:"Аккаунт, настройки и проверки берём на себя.",
s6:"Privacy policy и изображения для Play Store",d6:"Документы и привлекательная графика для страницы в магазине.",
s7:"Код игры на Unity",d7:"Игровая механика, реклама и оптимизация.",
s8:"Мобильное приложение на Flutter",d8:"Современное мобильное приложение на единой кодовой базе.",
s9:"Логотип и брендовые изображения",d9:"Узнаваемый и запоминающийся образ бренда.",
s10:"Тексты и контент-план для Instagram/Telegram",d10:"Готовый план для регулярного и целевого контента.",
s11:"Подключение CRM",d11:"Подключим клиентскую базу к нужным системам.",
whyT:"Почему Tapvora",
y1t:"Цена известна заранее",y1d:"Согласуем стоимость до начала работы. Никаких скрытых платежей.",
y2t:"Чёткие сроки",y2d:"Вы видите каждый этап и влияете на результат.",
y3t:"Всегда на связи",y3d:"Быстрые ответы и открытое общение в Telegram.",
howT:"Как мы работаем",howSub:"Четыре простых шага.",
st1:"Описываете задачу",sd1:"Напишите в Telegram в 2–3 предложениях.",
st2:"Называем цену и сроки",sd2:"Конкретное предложение в течение суток.",
st3:"Видите результат по этапам",sd3:"Проверяете и даёте обратную связь на каждом шаге.",
st4:"Сдаём проект",sd4:"Готовый продукт и все необходимые инструкции.",
workT:"Наши работы и игры",workSub:"Наши собственные продукты: ведём их от идеи до публикации.",
w1:"Мобильные и браузерные игры.",w2:"Android-игра на Unity.",w2tag:"Готовится к публикации в Google Play",
ctaT:"Опишите задачу в 2–3 предложениях — ответим с ценой и сроками в течение суток."
},
en:{
title:"Tapvora Studio — website, bot and app: built fast, priced fairly",
desc:"Tapvora Studio builds websites, Telegram bots and mobile apps: clear pricing, firm timelines and results you can see.",
contact:"Contact us",h1a:"Website, bot and app:",h1b:"built fast, priced fairly",
heroP:"We build mobile games, and now we put that hands-on experience to work for your business: clear pricing, firm timelines and results you can see.",
write:"Message us on Telegram",channel:"Our channel",
servicesT:"Services",servicesSub:"The price depends on the scope of work and is agreed in advance.",
s1:"Website: business card and landing page",d1:"A fast, mobile-ready site that turns visitors into customers.",
s2:"Web app and admin panel",d2:"Manage orders, customers and reports in one place.",
s3:"Online store with Click/Payme integration",d3:"A product catalog with online payments, ready to sell.",
s4:"Telegram bot",d4:"Automate orders, support and payments.",
s5:"Publishing your Android app on Google Play",d5:"We handle the account, setup and review requirements.",
s6:"Privacy policy and Play Store images",d6:"Store-ready policy documents and eye-catching graphics.",
s7:"Unity game code",d7:"Gameplay logic, ad integration and performance tuning.",
s8:"Flutter mobile app",d8:"A modern mobile app from a single codebase.",
s9:"Logo and brand images",d9:"A distinctive, memorable look for your brand.",
s10:"Instagram/Telegram copy and content plan",d10:"A ready plan for consistent, on-target content.",
s11:"CRM integration",d11:"We connect your customer data to the systems you use.",
whyT:"Why Tapvora",
y1t:"Upfront pricing",y1d:"We agree on the price before work begins. No hidden fees.",
y2t:"Firm timelines",y2d:"You see every stage and shape the result as we go.",
y3t:"Always in touch",y3d:"Quick replies and open communication on Telegram.",
howT:"How we work",howSub:"Four simple steps.",
st1:"You describe the task",sd1:"Tell us about it on Telegram in 2–3 sentences.",
st2:"We quote price and timeline",sd2:"A clear proposal within one day.",
st3:"You see progress at every stage",sd3:"Review and give feedback along the way.",
st4:"We hand it over",sd4:"A finished product with the guidance you need.",
workT:"Our work and games",workSub:"Our own products, taken from idea to release.",
w1:"Mobile and browser games.",w2:"An Android game built in Unity.",w2tag:"Preparing for Google Play release",
ctaT:"Describe your project in 2–3 sentences. You'll get a price and timeline within one day."
}};

var SKEY={s1:"sayt",s2:"panel",s3:"dokon",s4:"bot",s5:"play",s6:"maxfiylik",s7:"unity",s8:"mobil",s9:"logo",s10:"kontent",s11:"crm"};
var reduced=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches;
var desktop=window.matchMedia&&window.matchMedia("(hover: hover) and (min-width: 800px)").matches;
var main=document.getElementById("main");

function apply(l){
  var d=T[l]||T.uz;
  document.documentElement.lang=l;
  document.title=d.title;
  document.getElementById("metaDesc").setAttribute("content",d.desc);
  var els=document.querySelectorAll("[data-i18n]");
  for(var i=0;i<els.length;i++){var k=els[i].getAttribute("data-i18n");if(d[k])els[i].textContent=d[k];}
  var sv=document.querySelectorAll("a.svc");
  for(var m=0;m<sv.length;m++){
    var k=SKEY[(sv[m].querySelector("h3").getAttribute("data-i18n")||"")];
    sv[m].setAttribute("href","https://t.me/tapvora_admin?text="+encodeURIComponent({uz:"Salom! Saytingizdan yozyapman. Xizmat: ",ru:"Здравствуйте! Пишу с вашего сайта. Услуга: ",en:"Hi! I'm writing from your website. Service: "}[l]+sv[m].querySelector("h3").textContent+"."));
  }
  var bs=document.querySelectorAll("[data-lang]");
  for(var j=0;j<bs.length;j++)bs[j].classList.toggle("on",bs[j].getAttribute("data-lang")===l);
  document.getElementById("foot").textContent="© "+new Date().getFullYear()+" Tapvora Studio";
}
function setLang(l,anim){
  if(anim&&!reduced){
    main.classList.add("fading");
    setTimeout(function(){apply(l);main.classList.remove("fading");},150);
  }else apply(l);
}
var bs=document.querySelectorAll("[data-lang]");
for(var i=0;i<bs.length;i++){
  bs[i].addEventListener("click",function(){
    var l=this.getAttribute("data-lang");
    setLang(l,true);
    try{localStorage.setItem("lang",l);}catch(e){}
  });
}
var cur="uz";
try{var s=localStorage.getItem("lang");if(s&&T[s])cur=s;}catch(e){}
setLang(cur,false);

/* scroll: progress bar + header */
var prog=document.getElementById("prog"),top=document.getElementById("top"),tick=false;
function onScroll(){
  tick=false;
  var h=document.documentElement,max=h.scrollHeight-h.clientHeight,y=window.pageYOffset||h.scrollTop;
  prog.style.transform="scaleX("+(max>0?Math.min(y/max,1):0)+")";
  top.classList.toggle("scrolled",y>10);
}
window.addEventListener("scroll",function(){if(!tick){tick=true;requestAnimationFrame(onScroll);}},{passive:true});
onScroll();

/* card spotlight */
if(!reduced){
  document.addEventListener("mousemove",function(e){
    var c=e.target.closest&&e.target.closest(".svc");
    if(!c)return;
    var r=c.getBoundingClientRect();
    c.style.setProperty("--mx",(e.clientX-r.left)+"px");
    c.style.setProperty("--my",(e.clientY-r.top)+"px");
  },{passive:true});
}

/* reveal on scroll (hidden state only when JS adds the class) */
if(!reduced&&"IntersectionObserver" in window){
  document.documentElement.classList.add("js");
  var groups=document.querySelectorAll(".grid,.steps,section");
  var idx=new WeakMap();
  var rvs=document.querySelectorAll(".rv");
  var counter=new Map();
  for(var a=0;a<rvs.length;a++){
    var p=rvs[a].parentNode,n=counter.get(p)||0;
    rvs[a].style.transitionDelay=(n*60)+"ms";
    counter.set(p,n+1);
  }
  var io=new IntersectionObserver(function(es){
    es.forEach(function(en){
      if(!en.isIntersecting)return;
      var el=en.target;
      el.classList.add("in");
      io.unobserve(el);
      var dl=parseInt(el.style.transitionDelay)||0;
      setTimeout(function(){el.classList.remove("rv","in");el.style.transitionDelay="";},dl+900);
    });
  },{threshold:0.12,rootMargin:"0px 0px -4% 0px"});
  for(var b=0;b<rvs.length;b++)io.observe(rvs[b]);
}

/* logo 3D tilt (desktop only) */
var tilt=document.getElementById("tilt");
if(tilt&&desktop&&!reduced){
  var hero=document.querySelector(".hero"),raf=0,tx=0,ty=0;
  function clamp(v){return Math.max(-1,Math.min(1,v));}
  hero.addEventListener("mousemove",function(e){
    var r=tilt.getBoundingClientRect();
    var dx=clamp((e.clientX-(r.left+r.width/2))/(window.innerWidth/2));
    var dy=clamp((e.clientY-(r.top+r.height/2))/(window.innerHeight/2));
    ty=dx*6;tx=-dy*6;
    if(!raf)raf=requestAnimationFrame(function(){raf=0;tilt.style.transform="rotateX("+tx+"deg) rotateY("+ty+"deg)";});
  });
  hero.addEventListener("mouseleave",function(){tilt.style.transform="";});
}
})();
