# -*- coding: utf-8 -*-
"""AG 段宽、色块及零值检查。"""

GEOMETRY = r"""() => {
  const errors = [];
  for (const root of document.querySelectorAll('.ppt-queue-aging')) {
    const max = Number(root.dataset.scaleMax);
    const swatches = [...root.querySelectorAll('.ppt-queue-aging__swatch')];
    for (const track of root.querySelectorAll('.ppt-queue-aging__track')) {
      const trackWidth = track.getBoundingClientRect().width;
      const segments = [...track.querySelectorAll('.ppt-queue-aging__segment')];
      segments.forEach((seg, i) => {
        const value = Number(seg.dataset.value ?? seg.textContent.trim());
        const actual = seg.getBoundingClientRect().width;
        const target = trackWidth * value / max;
        if (Math.abs(actual - target) > 0.2) errors.push(`宽度 ${actual} ≠ ${target} px`);
        if (getComputedStyle(seg).backgroundColor !== getComputedStyle(swatches[i]).backgroundColor)
          errors.push(`第 ${i + 1} 色段与图例颜色不一致`);
        if (value === 0 && actual !== 0) errors.push(`零值色段仍占 ${actual} px`);
      });
    }
  }
  return errors;
}"""
