const updateBarTrends = () => {
  for (const series of document.querySelectorAll(".ppt-paired-bars__series")) {
    const bars = series.querySelectorAll(":scope > .ppt-paired-bars__value");
    if (bars.length !== 2) continue;
    const before = Number(bars[0].dataset.value);
    const after = Number(bars[1].dataset.value);
    series.dataset.trend = after > before ? "up" : after < before ? "down" : "flat";
    series.style.setProperty("--trend-level", (before + after) / 2 + "%");
  }
};
document.addEventListener("DOMContentLoaded", updateBarTrends);
