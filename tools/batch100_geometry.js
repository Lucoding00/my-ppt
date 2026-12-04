() => {
  // 补充通用渲染检查：绝对定位的节点、范围标注和线段不会被遗漏。
  const issues = [];
  const overlap = (a, b, tolerance = 2) =>
    Math.min(a.right, b.right) - Math.max(a.left, b.left) > tolerance &&
    Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top) > tolerance;
  const stage = document.querySelector('[class$="__stage"]');
  if (stage) {
    const sr = stage.getBoundingClientRect();
    const left = sr.left + stage.clientLeft, top = sr.top + stage.clientTop;
    const width = stage.clientWidth, height = stage.clientHeight;
    const nodes = [...stage.querySelectorAll('[class*="__node"]')].map(el => {
      const rect = el.getBoundingClientRect();
      return {name: el.innerText.replace(/\n/g, '/'), rect,
              cx: rect.left + rect.width / 2, cy: rect.top + rect.height / 2};
    });
    for (let i = 0; i < nodes.length; i++) {
      const a = nodes[i];
      if (a.rect.left < left - 2 || a.rect.top < top - 2 ||
          a.rect.right > left + width + 2 || a.rect.bottom > top + height + 2)
        issues.push(`节点超出画布：${a.name}`);
      for (let j = i + 1; j < nodes.length; j++)
        if (overlap(a.rect, nodes[j].rect)) issues.push(`节点重叠：${a.name} / ${nodes[j].name}`);
    }
    for (const el of stage.querySelectorAll('[class$="__zone"] b')) {
      for (const node of nodes)
        if (overlap(el.getBoundingClientRect(), node.rect))
          issues.push(`范围标签遮挡节点：${el.innerText} / ${node.name}`);
    }
    const intersect = (x0, y0, x1, y1, r) => {
      let low = 0, high = 1;
      const l = r.left + 1, t = r.top + 1, right = r.right - 1, bottom = r.bottom - 1;
      const dx = x1 - x0, dy = y1 - y0;
      for (const [p, q] of [[-dx, x0-l], [dx, right-x0], [-dy, y0-t], [dy, bottom-y0]]) {
        if (Math.abs(p) < 1e-8) { if (q < 0) return false; }
        else {
          const time = q / p;
          if (p < 0) low = Math.max(low, time); else high = Math.min(high, time);
          if (low > high) return false;
        }
      }
      return high > 0.02 && low < 0.98;
    };
    for (const edge of stage.querySelectorAll('[class*="__edge"]')) {
      const x = left + width * parseFloat(edge.style.getPropertyValue('--x')) / 100;
      const y = top + height * parseFloat(edge.style.getPropertyValue('--y')) / 100;
      const length = width * parseFloat(edge.style.getPropertyValue('--w')) / 100;
      const angle = parseFloat(edge.style.getPropertyValue('--r')) * Math.PI / 180;
      const x2 = x + length * Math.cos(angle), y2 = y + length * Math.sin(angle);
      const closest = (a, b) => nodes.reduce((best, n) =>
        Math.hypot(a-n.cx, b-n.cy) < Math.hypot(a-best.cx, b-best.cy) ? n : best, nodes[0]);
      const start = closest(x, y), end = closest(x2, y2);
      if (Math.hypot(x-start.cx, y-start.cy) > 3 || Math.hypot(x2-end.cx, y2-end.cy) > 3)
        issues.push(`连线端点未对齐：${start.name} → ${end.name}`);
      for (const node of nodes) {
        if (node !== start && node !== end && intersect(x, y, x2, y2, node.rect))
          issues.push(`连线穿过无关节点：${start.name} → ${end.name} / ${node.name}`);
        const mx = (x + x2) / 2, my = (y + y2) / 2;
        if (mx > node.rect.left + 1 && mx < node.rect.right - 1 &&
            my > node.rect.top + 1 && my < node.rect.bottom - 1)
          issues.push(`箭头被节点挡住：${start.name} → ${end.name} / ${node.name}`);
      }
    }
  }
  for (const rail of document.querySelectorAll('[class$="__rail"]')) {
    const rr = rail.getBoundingClientRect();
    const points = [...rail.querySelectorAll('[class*="__point"] b')];
    for (let i = 0; i < points.length; i++) {
      const a = points[i].getBoundingClientRect();
      if (a.left < rr.left - 2 || a.right > rr.right + 2)
        issues.push(`时间点标签越出时间轴：${points[i].innerText}`);
      for (let j = i + 1; j < points.length; j++)
        if (overlap(a, points[j].getBoundingClientRect()))
          issues.push(`时间点标签重叠：${points[i].innerText} / ${points[j].innerText}`);
    }
    for (const segment of rail.querySelectorAll('[class*="__segment"]')) {
      const r = segment.getBoundingClientRect();
      if (r.left < rr.left - 2 || r.right > rr.right + 2)
        issues.push(`时间区间越出时间轴：${segment.innerText}`);
    }
  }
  const loop = document.querySelector('[class*="__special--loop"]');
  if (loop) {
    const nodes = [...loop.querySelectorAll('[class*="__loop-node"]'),
                   loop.querySelector('[class$="__loop-core"]')].filter(Boolean);
    for (let i = 0; i < nodes.length; i++)
      for (let j = i + 1; j < nodes.length; j++)
        if (overlap(nodes[i].getBoundingClientRect(), nodes[j].getBoundingClientRect()))
          issues.push(`回路节点重叠：${nodes[i].innerText} / ${nodes[j].innerText}`);
  }
  return issues;
}
