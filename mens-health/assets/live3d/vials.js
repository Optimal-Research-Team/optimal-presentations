import{B as eo,D as S,E as x,F as L,G as H,H as ro,b as q,d as m,f as X,g as G,h as I,k as $,l as c,n as J,o as B,u as Y,v as Z,w as k,y as N,z as oo}from"./three-LYDYCBLL.js";var M=Math.PI/180,s=.65,b=.575,mo=.2,W=7.6,T=6.55,K=2.29,po=(T+K)/2,z={from:1.7,to:4.3,seam:52},vo=[{cap:"#c9972e",band:"#c9a04a",at:[-3.75,.35,-.6],lean:12,nod:3,spin:34,fill:5,scale:1},{cap:"#9884cf",band:"#a696c8",at:[.05,-.4,.9],lean:-2,nod:-2,spin:-8,fill:5.3,scale:1.12},{cap:"#868b86",band:"#8e918c",at:[3.8,.1,-.5],lean:-15,nod:2.5,spin:-38,fill:4.75,scale:1}],v={spring:150,drag:2.6,push:.15},ho=`
varying vec3 vWorld;
varying vec3 vWorldNormal;
varying float vUp;
void main() {
  vec4 world = modelMatrix * vec4( position, 1.0 );
  vWorld = world.xyz;
  vWorldNormal = normalize( mat3( modelMatrix ) * normal );
  vUp = position.y;
  gl_Position = projectionMatrix * viewMatrix * world;
}`,yo=`
uniform vec4 uSurface;
uniform vec3 uCore;
uniform vec3 uThin;
uniform vec3 uGlow;
uniform vec3 uKey;
varying vec3 vWorld;
varying vec3 vWorldNormal;
varying float vUp;
void main() {
  float under = uSurface.w - dot( uSurface.xyz, vWorld );
  if ( under < 0.0 ) discard;
  vec3 view = normalize( cameraPosition - vWorld );
  vec3 n = normalize( vWorldNormal );
  float ring = 1.0 - smoothstep( 0.0, 0.05, under );
  vec3 colour;
  if ( gl_FrontFacing ) {
    float facing = clamp( abs( dot( n, view ) ), 0.0, 1.0 );
    colour = mix( uThin, uCore, smoothstep( 0.05, 0.95, pow( facing, 0.75 ) ) );
    colour += uGlow * pow( 1.0 - facing, 2.5 ) * 0.5;
    float lit = smoothstep( 0.0, 1.0, dot( n, uKey ) * 0.5 + 0.5 );
    colour *= mix( 0.5, 1.3, lit );
    colour *= mix( 0.8, 1.0, smoothstep( 0.2, 3.2, vUp ) );
    float dip = smoothstep( 0.04, 0.1, under ) * ( 1.0 - smoothstep( 0.1, 0.36, under ) );
    colour *= 1.0 - 0.26 * dip;
    colour = mix( colour, uGlow * 1.2 + 0.1, ring * 0.9 );
  } else {
    float glint = pow( clamp( dot( uSurface.xyz, normalize( uKey + view ) ), 0.0, 1.0 ), 6.0 );
    colour = mix( uCore * 1.8, uThin * 1.25, 0.3 + glint * 0.5 );
    colour = mix( colour, uGlow * 1.15 + 0.08, ring * 0.7 );
  }
  gl_FragColor = vec4( colour, 1.0 );
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;function wo(_,E){return eo(512,256,(r,n,t)=>{r.fillStyle="#efece3",r.fillRect(0,0,n,t);let p=oo(E);for(let d=0;d<420;d++)r.fillStyle=`rgba(120,108,88,${.012+p()*.03})`,r.fillRect(p()*n,p()*t,2+p()*10,1);r.fillStyle=_,r.fillRect(0,t*.075,n,t*.085),r.fillStyle="rgba(40,30,20,0.12)",r.fillRect(0,t*.16,n,1);let h=(d,w)=>{let l=r.createLinearGradient(0,d,0,w);l.addColorStop(0,"rgba(70,60,44,0.34)"),l.addColorStop(1,"rgba(70,60,44,0)"),r.fillStyle=l,r.fillRect(0,Math.min(d,w),n,Math.abs(w-d))};h(0,5),h(t,t-5);let y=r.createLinearGradient(0,0,13,0);y.addColorStop(0,"rgba(50,42,30,0.4)"),y.addColorStop(1,"rgba(50,42,30,0)"),r.fillStyle=y,r.fillRect(0,0,13,t),r.fillStyle="rgba(255,255,255,0.7)",r.fillRect(n-4,0,2,t),r.fillStyle="rgba(60,50,36,0.5)",r.fillRect(n-1.5,0,1.5,t)})}var go=(_,E,r)=>ro(_,E,{...r,fov:20,target:[0,5.65,0],distance:43.4,elevation:12,sway:{degrees:15,seconds:9},exposure:1,room:.46,key:2.4,shadow:{floor:.6,centre:[0,.4],size:24,reach:12,opacity:.44,blur:7}},async n=>{await N();let t=T-.36,p=[...S(0,s,s,-90,0,16),[s,t],...Array.from({length:9},(a,i)=>[s+.075*Math.sin(Math.PI*(i+1)/10),t+.32*(i+1)/10]),[s,t+.32],[s,W],[.62,W+.06],[.585,W+.06]],h=x(p,72),y=L(n.room,{reflect:2.5,edge:.95,body:.085,bodyColour:"#7d8985",roughness:.1}),d=L(n.room,{back:!0,reflect:1.2,edge:.6,body:.03,bodyColour:"#7d8985",roughness:.1}),w=L(n.room,{reflect:.35,edge:.6,body:0,roughness:.1}),l=K,ao=[[.4,-.02],[.6,-.02],[.78,0],[.815,.03],[.832,.09],[.832,.6],[.826,.655],[.798,.69],[.796,.74],[.796,1.96],...S(.716,1.98,.08,0,68,5),[.672,l-.05],...S(.63,l-.045,.045,25,90,3),[.585,l],[.56,l-.012],[.548,l-.075],[.45,l-.085],[.415,l-.11],[.4,l-.36],[0,l-.36]],no=x(ao,144,{count:26,depth:.048,from:.76,to:1.94});await N();let to=new Z({color:"#4f4a45",roughness:.72}),lo=new J(.397,32),V=z.to-z.from,io=new B(s+.014,s+.014,V,72,1,!0,z.seam*M,Math.PI*2),so=new B(s+.006,s+.006,V+.075,72,1,!0),co=new $({color:"#2e2921",transparent:!0,opacity:.3,depthWrite:!1}),uo=new m(-.62,.6,.5).normalize(),fo=vo.map((a,i)=>{let o=new G,f=new G,u=new G;o.add(f),f.add(u),o.position.set(a.at[0],6.65+a.at[1],a.at[2]),o.scale.setScalar(a.scale),f.rotation.set(a.nod*M,0,a.lean*M),u.position.y=-po,u.rotation.y=a.spin*M,n.turntable.add(o);let P=new X(0,1,0,0),O=new c(x([...S(0,mo+b,b-.003,-90,0,16),[b-.003,a.fill+.75]],56),new Y({uniforms:{uSurface:{value:P},uCore:{value:new I("#5c0a13")},uThin:{value:new I("#cb1e29")},uGlow:{value:new I("#ff5a47")},uKey:{value:uo}},vertexShader:ho,fragmentShader:yo,side:q})),R=new c(h,d);R.renderOrder=3;let e=new c(x([[b,a.fill-.2],[b,W]],56),w);e.renderOrder=4;let Q=new c(h,y);Q.renderOrder=5;let A=new c(no,H(new k({color:a.cap,roughness:.42,metalness:0,clearcoat:.7,clearcoatRoughness:.3}),3));A.position.y=T,A.scale.set(1.09,1,1.09);let U=new c(lo,to);U.rotation.x=-Math.PI/2,U.position.y=T+K-.355;let j=wo(a.band,11+i*7);j.anisotropy=n.anisotropy;let D=new c(io,H(new k({map:j,roughness:.6,metalness:0,clearcoat:.7,clearcoatRoughness:.24}),2.4));D.position.y=(z.from+z.to)/2;let F=new c(so,co);return F.position.y=D.position.y,F.renderOrder=2,u.add(O,R,e,Q,A,U,D,F),{spec:a,float:o,tilt:f,body:u,surface:P,phase:i*2.1,height:o.position.y,level:new m,tip:{x:0,z:0,vx:0,vz:0},was:new m,velocity:new m,frames:0}}),g=new m,C=new m;return n.ready(({time:a,delta:i})=>{fo.forEach(o=>{let{spec:f,float:u,tilt:P,body:O,surface:R,tip:e}=o;u.position.y=o.height+.09*Math.sin(2*Math.PI*a/5.2+o.phase),P.rotation.z=(f.lean+.7*Math.sin(2*Math.PI*a/7.4+o.phase*1.7))*M,u.updateWorldMatrix(!0,!0),o.level.set(0,f.fill,0),O.localToWorld(o.level),i>0&&(C.copy(o.level).sub(o.was).divideScalar(i),o.frames===0?(e.vx=.55*(o.phase>2?-1:1),e.vz=.25):o.frames>1&&(e.vx-=v.push*(C.x-o.velocity.x),e.vz-=v.push*(C.z-o.velocity.z)),o.velocity.copy(C),o.frames++,e.vx+=(-v.spring*e.x-v.drag*e.vx)*i,e.vz+=(-v.spring*e.z-v.drag*e.vz)*i,e.x=Math.max(-.2,Math.min(.2,e.x+e.vx*i)),e.z=Math.max(-.2,Math.min(.2,e.z+e.vz*i))),o.was.copy(o.level),g.set(e.x,1,e.z).normalize(),R.set(g.x,g.y,g.z,g.dot(o.level))})})}),bo=go;export{bo as default};
