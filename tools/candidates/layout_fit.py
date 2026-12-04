# -*- coding: utf-8 -*-
"""候选槽位中的示例可读性补充检查。

通用渲染探针只能检查实际溢出；这里保守排除几种没有溢出但已难以阅读的情形。
只针对内置样例，不改变正式组件的 CSS 或声称检查了所有组件的所有视觉细节。
"""

SAMPLE_FIT = r"""() => {
  const issues = [];
  const shortName = el => {
    const cls = [...el.classList].find(name => name.startsWith('ppt-'));
    return cls ? '.' + cls : el.tagName.toLowerCase();
  };
  const intersects = (a, b, gap = 0) =>
    a.left < b.right + gap && a.right + gap > b.left &&
    a.top < b.bottom + gap && a.bottom + gap > b.top;
  const add = message => { if (!issues.includes(message)) issues.push(message); };

  // 中文短标签不应被窄列挤成三个以上的一字行（自然换成两行不拦截）。
  for (const el of document.querySelectorAll('[data-slot] *')) {
    const css = getComputedStyle(el);
    if (css.display === 'none' || css.visibility === 'hidden') continue;
    for (const node of el.childNodes) {
      if (node.nodeType !== Node.TEXT_NODE) continue;
      const text = node.textContent.trim().replace(/\s+/g, '');
      const han = (text.match(/[\u3400-\u9fff]/g) || []).length;
      if (han < 4 || han > 12 || text.length > 16) continue;
      const range = document.createRange(); range.selectNodeContents(node);
      const lines = [...range.getClientRects()].filter(r => r.width > 0 && r.height > 0);
      range.detach();
      if (lines.length >= 3 && lines.filter(r => r.width <= parseFloat(css.fontSize) * 1.5).length >= 2)
        add('短标签被挤成逐字换行：' + shortName(el));
    }
  }

  // AG 段内的数量必须有足够空间；细段应按正式组件约定转为 tiny + 明细，
  // 此处只判断 Playbook 样例，绝不通过改变数据或条宽来伪造适配。
  for (const seg of document.querySelectorAll('.ppt-queue-aging__segment:not(.ppt-queue-aging__segment--tiny)')) {
    if (!seg.textContent.trim()) continue;
    const box = seg.getBoundingClientRect(), css = getComputedStyle(seg);
    const range = document.createRange(); range.selectNodeContents(seg);
    const label = range.getBoundingClientRect(); range.detach();
    if (label.left < box.left + parseFloat(css.borderLeftWidth) + 2 ||
        label.right > box.right - parseFloat(css.borderRightWidth) - 2)
      add('AG 色段数值过窄，须使用细段明细');
  }

  // 带回退状态机的箭头和回退文字是绝对定位，不能撞到状态卡或彼此重叠。
  for (const stage of document.querySelectorAll('.ppt-state-machine__stage')) {
    const nodes = [...stage.querySelectorAll('.ppt-state-machine__node')].map(el => el.getBoundingClientRect());
    const labels = [...stage.querySelectorAll('.ppt-state-machine__arrow em, .ppt-state-machine__back span')];
    const bounds = stage.getBoundingClientRect();
    for (let i = 0; i < labels.length; i++) {
      const rect = labels[i].getBoundingClientRect();
      if (rect.left < bounds.left - 1 || rect.right > bounds.right + 1 ||
          nodes.some(node => intersects(rect, node, 1))) add('SF 箭头或回退标签与状态卡重叠');
      for (let j = i + 1; j < labels.length; j++)
        if (intersects(rect, labels[j].getBoundingClientRect(), 1)) add('SF 标签相互重叠');
    }
  }

  // 矩阵行在短槽里可能仍有正高度，但文字行框已顶到相邻行。
  // 通用探针对字形上下留有容差，这里单独要求文字落在格子边框内。
  const matrixCells = [
    '.ppt-raci-matrix__cell', '.ppt-raci-matrix__name',
    '.ppt-risk-heat__cell', '.ppt-risk-heat__name',
    '.ppt-score-matrix__cell', '.ppt-score-matrix__name',
    '.ppt-priority-matrix__cell', '.ppt-priority-matrix__name',
    '.ppt-delta-heat__cell', '.ppt-delta-heat__name',
    '.ppt-channel-partner__stage', '.ppt-channel-partner__lane',
  ];
  for (const el of document.querySelectorAll(matrixCells.join(','))) {
    const box = el.getBoundingClientRect(), css = getComputedStyle(el);
    const top = box.top + parseFloat(css.borderTopWidth), bottom = box.bottom - parseFloat(css.borderBottomWidth);
    for (const node of el.childNodes) {
      if (node.nodeType !== Node.TEXT_NODE || !node.textContent.trim()) continue;
      const range = document.createRange(); range.selectNodeContents(node);
      const lines = [...range.getClientRects()]; range.detach();
      if (lines.some(line => line.top < top - .75 || line.bottom > bottom + .75))
        add('矩阵行文字顶出格子：' + shortName(el));
    }
  }

  // BF 抑制标记与中央回路需要留白；几何检查已另行验证拓扑。
  for (const stage of document.querySelectorAll('.ppt-balance-loop__stage')) {
    const sign = stage.querySelector('.ppt-balance-loop__sign');
    if (!sign) continue;
    const rect = sign.getBoundingClientRect();
    const obstacles = stage.querySelectorAll('.ppt-balance-loop__core, .ppt-balance-loop__node');
    if ([...obstacles].some(node => intersects(rect, node.getBoundingClientRect(), 3)))
      add('BF 抑制标记与节点过于接近');
  }
  return issues;
}"""
