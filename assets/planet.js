/* Tapvora planet: the studio mark as a live, ray-traced world. No libraries. */
(function(){
"use strict";
var VS="attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}";
var FS=["precision highp float;",
"uniform vec2 R,C,M;uniform float T,S,I;",
"float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}",
"float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}",
"float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*n(p);p=p*2.03+7.1;a*=.5;}return s;}",
"mat2 r2(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}",
"float box(vec2 p,vec2 b,float r){vec2 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,q.y),0.)-r;}",
/* ring: returns rgba, premultiplied by coverage */
"vec4 ring(vec3 p,vec3 L,vec3 V){float d=length(p.xz),a=atan(p.z,p.x);float w=.0045*S+.004;",
" float b=smoothstep(1.42-w,1.42+w,d)*(1.-smoothstep(1.60-w,1.60+w,d));",
" float b2=smoothstep(1.655-w,1.655+w,d)*(1.-smoothstep(1.70-w,1.70+w,d))*.55;",
" float b3=smoothstep(1.30,1.31,d)*(1.-smoothstep(1.355,1.365,d))*.22;",
" float g=.82+.18*sin(d*210.)*(1.-smoothstep(1.,4.,S));",
" float dust=step(.965,h(floor(vec2(a*70.+T*.6,d*46.))))*smoothstep(1.25,1.4,d)*(1.-smoothstep(1.75,2.05,d))*.55;",
" vec3 teal=vec3(.13,.80,.74),wh=vec3(.93,.97,1.);",
" vec3 c=mix(teal,wh,smoothstep(-.35,.55,p.z))*g;",
" float run=pow(.5+.5*cos(a-T*.55),34.)*1.05+pow(.5+.5*cos(a-T*.55+2.6),60.)*.6;",
" vec3 o=p,dd=-L;float B=dot(o,L),D=B*B-dot(o,o)+1.;float sh=(B<0.&&D>0.)?.16:1.;",
" c*=sh*(.72+.4*max(0.,dot(normalize(p),L)));c+=vec3(.55,1.,.95)*run*(b+b2);",
" float al=clamp(b*.96+b2+b3+dust,0.,1.);return vec4(c*al,al);}",
"void main(){",
" vec2 uv=(gl_FragCoord.xy-C)/S/R.y;vec2 px=gl_FragCoord.xy;float pxs=1./(S*R.y);",
" vec2 q=gl_FragCoord.xy/R.y;",
/* deep space */
" vec3 col=vec3(.031,.043,.078);",
" float neb=fbm(q*1.7+vec2(T*.008,3.));float neb2=fbm(q*2.6-vec2(T*.006,1.));",
" col+=vec3(.21,.13,.52)*pow(neb,2.4)*.85+vec3(.03,.32,.34)*pow(neb2,3.2)*.75;",
" for(int k=0;k<3;k++){float s=46.+float(k)*38.;vec2 sp=q*s+M*(1.4-float(k)*.4)+vec2(T*.02*float(k+1),0.);vec2 id=floor(sp),f=fract(sp)-.5;float r=h(id+float(k)*19.);",
"  if(r>.93){vec2 o=vec2(h(id+3.),h(id+7.))-.5;float dd=length(f-o*.7);float tw=.55+.45*sin(T*(1.+r*3.)+r*60.);col+=mix(vec3(.7,.95,1.),vec3(.85,.8,1.),h(id+9.))*smoothstep(.10,.0,dd)*tw*(r-.92)*11.;}}",
/* shooting star */
" float cy=floor(T/7.);float tt=fract(T/7.)*7.;vec2 a0=vec2(.35+h(vec2(cy,1.))*1.1,.98-h(vec2(cy,2.))*.25);vec2 dir=normalize(vec2(-1.,-.42));vec2 hd=a0+dir*tt*1.1;vec2 e=q-hd;float al=clamp(dot(e,-dir),0.,.22);float sd=length(e+dir*al);",
" col+=vec3(.7,1.,.97)*smoothstep(.0028,.0,sd)*(1.-al/.22)*step(tt,1.4)*smoothstep(0.,.25,tt);",
/* camera: orthographic keeps the mark recognisable */
" vec3 ro=vec3(uv*2.,4.),rd=vec3(0,0,-1);",
" mat2 rx=r2(.30+M.y*.10),rz=r2(.42),ry=r2(M.x*.16);",
" vec3 L=normalize(vec3(-.62,.60,.62));",
/* ring space */
" vec3 o=ro,d=rd,l=L;o.xy=rz*o.xy;d.xy=rz*d.xy;l.xy=rz*l.xy;o.yz=rx*o.yz;d.yz=rx*d.yz;l.yz=rx*l.yz;",
" float tr=-o.y/d.y;vec3 rp=o+d*tr;vec4 rg=ring(rp,l,-d);",
/* glow behind */
" float dist=length(uv*2.);col+=vec3(.10,.55,.62)*exp(-max(dist-1.,0.)*3.1)*.26*I+vec3(.30,.18,.85)*exp(-max(length(uv*2.-vec2(.35,-.35))-1.,0.)*2.4)*.24*I;",
" float b=dot(ro,rd),D=b*b-dot(ro,ro)+1.;",
" bool front=true;float cov=0.;",
" vec3 pc=vec3(0.);float ts=1e5;",
" if(dist<1.+2.*pxs){float z=sqrt(max(0.,1.-dist*dist));vec3 N=normalize(vec3(uv*2.,z));ts=4.-z;",
"  vec3 s=N;s.xz=ry*s.xz;s.yz=r2(M.y*.12)*s.yz;",
"  vec3 sb=s;sb.xy=r2(.30)*sb.xy;float lon=atan(sb.x,sb.z)+T*.05;float w=fbm(vec2(lon*2.2,sb.y*3.)+T*.01);",
"  float bands=fbm(vec2(lon*1.1+w*.9,sb.y*7.+w*2.2));",
"  vec3 A=vec3(.16,.93,.86),B2=vec3(.49,.37,1.);",
"  vec3 base=mix(A,B2,smoothstep(-.95,.95,(s.x-s.y)*.72+(bands-.5)*.55));",
"  base*=.72+.55*bands;base=mix(base,vec3(.80,1.,.98),smoothstep(.62,.82,bands)*.30);",
/* the T, engraved into the surface */
"  float tt2=min(box(s.xy-vec2(0.,.375),vec2(.44,.118),.045),box(s.xy-vec2(0.,.03),vec2(.135,.462),.045));if(s.z<0.)tt2=1.;",
"  float e1=.006+pxs*1.5;float inT=1.-smoothstep(-e1,e1,tt2);float rim=smoothstep(.055,.0,abs(tt2+.028))*inT;",
"  vec3 Nn=N;Nn.xy+=rim*.55*vec2(.6,-.8);Nn=normalize(Nn);",
"  float df=max(0.,dot(N,L));float dT=max(0.,dot(Nn,L));",
"  float wrap=max(0.,(dot(N,L)+.35)/1.35);",
"  pc=base*(wrap*.92+.035);",
"  vec3 Hh=normalize(L+vec3(0,0,1));pc+=vec3(.9,1.,1.)*pow(max(0.,dot(N,Hh)),42.)*.42;",
"  vec3 tc=vec3(.028,.040,.085)+vec3(.10,.55,.60)*rim*dT*.9+vec3(.12,.16,.30)*pow(max(0.,dot(N,Hh)),12.)*.5;",
"  pc=mix(pc,tc,inT);",
/* ring shadow on the globe */
"  vec3 so=N;so.xy=rz*so.xy;so.yz=rx*so.yz;float k=-so.y/l.y;if(k>0.){float rr=length((so+l*k).xz);float sh=smoothstep(1.38,1.47,rr)*(1.-smoothstep(1.55,1.68,rr));pc*=1.-.42*sh;}",
"  float fr=pow(1.-z,3.2);pc+=mix(vec3(.25,1.,.94),vec3(.55,.42,1.),smoothstep(-.7,.7,N.x-N.y))*fr*(.25+.95*max(0.,dot(N,L)+.45));",
"  pc=pc*(1.+pc*.16)/(1.+pc*.62);pc=mix(vec3(dot(pc,vec3(.3,.59,.11))),pc,1.18)*1.12;",
"  cov=1.-smoothstep(1.-1.5*pxs*2.,1.+pxs,dist);}",
" vec4 back=tr>ts?rg:vec4(0.);vec4 fr=tr<=ts?rg:vec4(0.);if(cov<=0.){back=rg;fr=vec4(0.);}",
" col=col*(1.-back.a*I)+back.rgb*I;",
" col=mix(col,pc,cov*I);",
" col=col*(1.-fr.a*I)+fr.rgb*I;",
" vec2 v=gl_FragCoord.xy/R-.5;col*=1.-dot(v,v)*.35;",
" col+=(h(px+fract(T))-.5)/200.;",
" gl_FragColor=vec4(pow(col,vec3(.94)),1.);}"].join("\n");

window.TapvoraPlanet=function(canvas,opts){
  opts=opts||{};
  var gl=canvas.getContext("webgl",{alpha:false,antialias:false,powerPreference:"low-power",failIfMajorPerformanceCaveat:!opts.keep,preserveDrawingBuffer:!!opts.keep});
  if(!gl)return null;
  /* no real GPU: keep the pre-rendered picture instead of burning the CPU */
  var di=gl.getExtension("WEBGL_debug_renderer_info"),rn=String(gl.getParameter(di?di.UNMASKED_RENDERER_WEBGL:gl.RENDERER));
  if(!opts.keep&&/swiftshader|llvmpipe|software|basic render/i.test(rn))return null;
  function sh(t,s){var o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);return o}
  var par=gl.getExtension("KHR_parallel_shader_compile"),v=sh(gl.VERTEX_SHADER,VS),f=sh(gl.FRAGMENT_SHADER,FS);
  var pr=gl.createProgram();gl.attachShader(pr,v);gl.attachShader(pr,f);gl.linkProgram(pr);
  var U={};
  function init(){
    if(!gl.getProgramParameter(pr,gl.LINK_STATUS)){if(window.console)console.warn(gl.getShaderInfoLog(f));return false}
    gl.useProgram(pr);gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
    var loc=gl.getAttribLocation(pr,"p");gl.enableVertexAttribArray(loc);gl.vertexAttribPointer(loc,2,gl.FLOAT,false,0,0);
    ["R","C","M","T","S","I"].forEach(function(k){U[k]=gl.getUniformLocation(pr,k)});self.size();return true}
  var W=0,H=0,dpr=1,q=opts.quality||1;
  var self={
    /* compile off the main thread where the browser can; call back when drawable */
    ready:function(cb){(function w(){if(par&&!gl.getProgramParameter(pr,par.COMPLETION_STATUS_KHR))return setTimeout(w,30);if(init())cb()})()},
    size:function(){dpr=Math.min(window.devicePixelRatio||1,opts.maxDpr||1.5)*q;W=canvas.width=Math.max(1,Math.round(canvas.clientWidth*dpr));H=canvas.height=Math.max(1,Math.round(canvas.clientHeight*dpr));gl.viewport(0,0,W,H)},
    quality:function(k){q=k;self.size()},
    draw:function(t,mx,my,sc){
      var wide=canvas.clientWidth>900,cx=wide?.725:.5,cy=wide?.5:.70,s=wide?Math.min(.60,.60*canvas.clientWidth/canvas.clientHeight/1.6):Math.min(.42,.50*canvas.clientWidth/canvas.clientHeight);
      cy+=(sc||0)*.22;
      gl.uniform2f(U.R,W,H);gl.uniform2f(U.C,W*cx,H*cy);gl.uniform2f(U.M,mx||0,my||0);gl.uniform1f(U.T,t);gl.uniform1f(U.S,s*(1+(sc||0)*.12));gl.uniform1f(U.I,1);
      gl.drawArrays(gl.TRIANGLES,0,3)}
  };
  return self;
};
})();
