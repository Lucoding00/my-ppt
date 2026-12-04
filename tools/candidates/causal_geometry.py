# -*- coding: utf-8 -*-
"""因果图节点、方向与连线几何检查，供浏览器回归与版式适配使用。"""

PAIRS = {
    'IP': {'start-direct': ('start', 'direct'), 'start-mediator': ('start', 'mediator'),
           'direct-combine': ('direct', 'combine'), 'mediator-indirect': ('mediator', 'indirect'),
           'indirect-combine': ('indirect', 'combine'), 'combine-outcome': ('combine', 'outcome')},
    'TC': {'check-treatment': ('check', 'treatment'), 'check-control': ('check', 'control'),
           'treatment-result': ('treatment', 'treated-result'), 'control-result': ('control', 'control-result'),
           'treated-comparison': ('treated-result', 'comparison'),
           'control-comparison': ('control-result', 'comparison')},
}


GEOMETRY = r"""({root, pairs, loop}) => {
  const problems = [], stage = document.querySelector('.' + root + '__stage');
  if (!stage) return ['缺少舞台'];
  const s = stage.getBoundingClientRect();
  const nodes = [...stage.querySelectorAll('.' + root + '__node')];
  const core = stage.querySelector('.' + root + '__core');
  const all = core ? [...nodes, core] : nodes;
  const overlap = (a, b) => Math.min(a.right,b.right)-Math.max(a.left,b.left)>2 &&
                               Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>2;
  for (let i=0; i<all.length; i++) {
    const a=all[i].getBoundingClientRect();
    if (a.left<s.left-2 || a.top<s.top-2 || a.right>s.right+2 || a.bottom>s.bottom+2)
      problems.push('节点越出舞台：' + all[i].innerText);
    for(let j=i+1;j<all.length;j++) if(overlap(a,all[j].getBoundingClientRect()))
      problems.push('节点重叠：' + all[i].innerText + ' / ' + all[j].innerText);
  }
  if(loop) {
    const inhibit=stage.querySelector('.'+root+'__edge--left');
    const mark=getComputedStyle(inhibit,'::after');
    if(!inhibit.classList.contains(root+'__edge--inhibit') || parseFloat(mark.borderTopWidth)<2 ||
       mark.borderTopColor!=='rgb(192, 0, 0)') problems.push('抑制端标记缺失');
    for (const side of ['top','right','bottom']) {
      const edge=stage.querySelector('.'+root+'__edge--'+side);
      if(getComputedStyle(edge,'::before').content !== '"+"') problems.push('正向标记缺失：'+side);
    }
  } else {
    const center = (node) => { const r=node.getBoundingClientRect(); return [(r.left+r.right)/2,(r.top+r.bottom)/2]; };
    const crosses = (x,y,x2,y2,r) => {
      let low=0, high=1, dx=x2-x, dy=y2-y;
      for(const [p,q] of [[-dx,x-r.left-1],[dx,r.right-1-x],[-dy,y-r.top-1],[dy,r.bottom-1-y]]) {
        if(Math.abs(p)<1e-8){if(q<0)return false;} else {const t=q/p;if(p<0)low=Math.max(low,t);else high=Math.min(high,t);if(low>high)return false;}
      } return high>0.02 && low<0.98;
    };
    for(const [edgeName,[from,to]] of Object.entries(pairs)) {
      const edge=stage.querySelector('.'+root+'__edge--'+edgeName);
      const start=stage.querySelector('.'+root+'__node--'+from);
      const end=stage.querySelector('.'+root+'__node--'+to);
      if(!edge || !start || !end){problems.push('缺少连线或节点：'+edgeName);continue;}
      const cs=getComputedStyle(edge), m=new DOMMatrixReadOnly(cs.transform), length=parseFloat(cs.width);
      const x=s.left+stage.clientLeft+parseFloat(cs.left), y=s.top+stage.clientTop+parseFloat(cs.top);
      const x2=x+length*m.a, y2=y+length*m.b;
      const a=center(start), b=center(end);
      if(Math.hypot(x-a[0],y-a[1])>3 || Math.hypot(x2-b[0],y2-b[1])>3)
        problems.push('连线端点不对应节点：'+edgeName);
      const arrow=getComputedStyle(edge,'::after');
      if(parseFloat(arrow.borderLeftWidth)<4) problems.push('缺少方向箭头：'+edgeName);
      for(const node of nodes) {
        const r=node.getBoundingClientRect(), mx=(x+x2)/2, my=(y+y2)/2;
        if(node!==start && node!==end && crosses(x,y,x2,y2,r)) problems.push('连线穿过无关节点：'+edgeName);
        if(mx>r.left+1 && mx<r.right-1 && my>r.top+1 && my<r.bottom-1)
          problems.push('方向箭头被节点遮挡：'+edgeName);
      }
    }
  }
  return problems;
}"""
