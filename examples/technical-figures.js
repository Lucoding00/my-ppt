const xml = value => String(value ?? "").replace(/[<>&"']/g, c => ({"<":"&lt;",">":"&gt;","&":"&amp;",'"':"&quot;","'":"&apos;"}[c]));
class TechnicalFigure extends HTMLElement {
  connectedCallback() {
    if (this.shadowRoot) return;
    const root = this.attachShadow({mode:"open"});
    const data = JSON.parse(this.querySelector('script[type="application/json"]').textContent);
    root.innerHTML = '<style>:host{display:block;min-width:0}svg{display:block;width:100%;height:auto;color:#27272a;font-family:"Microsoft YaHei",sans-serif}text{fill:currentColor}.caption{font-size:16px;fill:#57545a}.accent{fill:#aa1527}.title{font-size:23px;font-weight:700}</style>'
      + '<svg role="img" aria-label="'+xml(this.getAttribute("aria-label"))+'" viewBox="0 0 920 320">'+this.draw(data)+'</svg>';
  }
}
const txt=(x,y,text,attrs="")=>'<text x="'+x+'" y="'+y+'" '+attrs+'>'+xml(text)+'</text>';
class ContributionBridge extends TechnicalFigure {
  draw({start,changes,unit}) {
    let sum=start.value;
    const bars=[{name:start.name,from:0,to:sum,total:true},...changes.map(c=>{
      const from=sum;sum+=c.value;return {name:c.name,from,to:sum,total:false};
    }),{name:"期末",from:0,to:sum,total:true}];
    const values=bars.flatMap(c=>[c.from,c.to]);
    const low=Math.min(...values), high=Math.max(...values);
    const y=v=>245-(v-low)/(high-low||1)*172;
    const pitch=820/bars.length,w=Math.min(84,pitch*.56);
    return txt(34,31,unit,'class="caption"')+bars.map((c,i)=>{
      const x=50+pitch*(i+.5), top=Math.min(y(c.from),y(c.to)),h=Math.abs(y(c.from)-y(c.to));
      const delta=c.to-c.from;
      let html='<rect x="'+(x-w/2)+'" y="'+top+'" width="'+w+'" height="'+Math.max(1,h)+'" fill="'+(c.total?(i?'#a71529':'#56545b'):delta<0?'#969298':'#ce626d')+'"/>';
      if(i<bars.length-1)html+='<path d="M'+(x+w/2)+' '+y(c.to)+'h'+(pitch-w)+'" fill="none" stroke="#aaa" stroke-dasharray="4 3"/>';
      return html+txt(x,top-12,c.total?c.to:(delta>0?'+':'')+delta,'text-anchor="middle" class="title"')+txt(x,282,c.name,'text-anchor="middle"');
    }).join('')+'<path d="M45 '+y(0)+'H878" stroke="#999"/>';
  }
}
class PriorityMap extends TechnicalFigure {
  draw({axes,items}) {
    const left=120,top=45,w=510,h=218;
    let out='<rect x="120" y="45" width="255" height="109" fill="#faeeee"/><path d="M120 45V263H630 M375 45V263 M120 154H630" fill="none" stroke="#aaa"/>';
    out+=txt(left,27,axes[1]+' ↑','class="caption"')+txt(630,294,axes[0]+' →','text-anchor="end" class="caption"');
    items.forEach(({name,x,y},i)=>{
      const px=left+x*w,py=top+(1-y)*h;
      const color=x<.5&&y>.5?'#af1729':'#56565d';
      out+='<circle cx="'+px+'" cy="'+py+'" r="14" fill="'+color+'"/>'+txt(px,py+5,i+1,'text-anchor="middle" style="fill:white;font:bold 14px Arial"')
        +txt(675,83+i*46,String(i+1).padStart(2,'0'),'class="accent" font-weight="700"')+txt(718,83+i*46,name);
    });
    return out;
  }
}
class EquipmentCallouts extends TechnicalFigure {
  draw({parts}) {
    let picture='<defs><linearGradient id="metal"><stop stop-color="#f6f6f7"/><stop offset=".53" stop-color="#c8c9cc"/><stop offset="1" stop-color="#e4e4e6"/></linearGradient><pattern id="mesh" width="6" height="5" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="#56545a"/></pattern></defs>';
    picture+='<g transform="matrix(1 .16 -.64 .40 140 122)"><rect width="300" height="190" rx="8" fill="#b3b4b8"/><rect x="8" y="8" width="284" height="174" rx="5" fill="#dedee0"/>';
    for(let i=0;i<4;i++)picture+='<circle cx="'+(35+i*54)+'" cy="140" r="21" fill="#77787e"/><circle cx="'+(35+i*54)+'" cy="140" r="13" fill="#ccc"/>';
    picture+='<rect x="70" y="27" width="88" height="64" fill="#57585e"/><rect x="79" y="35" width="70" height="48" fill="#a6a8ac"/>';
    for(let i=0;i<6;i++)picture+='<rect x="'+(186+i*12)+'" y="23" width="6" height="74" fill="#74757a"/>';
    picture+='</g><path d="m18 198 300 48v32L18 230Z" fill="url(#metal)"/><path d="m318 246 122-76v32l-122 76Z" fill="#95969b"/><path d="m26 206 278 44v18L26 223Z" fill="url(#mesh)"/><path d="m22 95 119-70 297 47-120 71Z" fill="url(#metal)" stroke="#acadb0"/><path d="m22 95 296 48v6L22 101Z" fill="#929399"/><path d="m318 143 120-71v6l-120 71Z" fill="#78797d"/>';
    [[210,75],[226,160],[112,216]].forEach(([x,y],i)=>{
      const cy=52+i*91;picture+='<path d="M'+x+' '+y+'H'+(447+i*9)+'L501 '+cy+'H534" stroke="#9f777b" fill="none"/><circle cx="'+x+'" cy="'+y+'" r="4" fill="#af1729"/>';
      picture+=txt(548,cy+4,'0'+(i+1),'class="accent" font-weight="700"')+txt(590,cy+5,parts[i].name,'class="title"')+txt(590,cy+32,parts[i].detail,'class="caption"');
    });return picture;
  }
}
customElements.define("equipment-callouts",EquipmentCallouts);
customElements.define("contribution-bridge",ContributionBridge);
customElements.define("priority-map",PriorityMap);
