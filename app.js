const commentarySets = [
  {
    gwei: 18,
    pressure: "Calm",
    move: "Ape now if the chart is already moving",
    window: "Next 32 minutes",
    commentary:
      "The board is printing a low-friction lane. If you're chasing a trend, this is one of the cleaner windows before the next crowd rush.",
    trends: [
      ["BTC memes", "barely breathing"],
      ["Base chatter", "warm but not cooked"],
      ["L2 bridges", "cheap enough to think"],
    ],
  },
  {
    gwei: 42,
    pressure: "Bearable",
    move: "Wait for a candle reset",
    window: "Next 18 minutes",
    commentary:
      "Gas is annoying, not apocalyptic. You can still ape, but the smarter play is to let the current crowd pay the toll first.",
    trends: [
      ["DeFi alpha", "active"],
      ["NFT bids", "selective"],
      ["Microcaps", "still spinning"],
    ],
  },
  {
    gwei: 88,
    pressure: "Volatile",
    move: "Only size in if conviction is loud",
    window: "Next 9 minutes",
    commentary:
      "This is pure degen weather. Entries are possible, but every click feels like donating to validators unless the setup is truly obvious.",
    trends: [
      ["AI coins", "overheated"],
      ["Meme perps", "redlining"],
      ["Onchain sniping", "expensive"],
    ],
  },
];
const el = (id) => document.getElementById(id);
const wheel = el("wheel");
function pickState() { return commentarySets[Math.floor(Math.random() * commentarySets.length)]; }
function renderState(state) {
  el("gweiValue").textContent = state.gwei;
  el("pressureLabel").textContent = state.pressure;
  el("moveLabel").textContent = state.move;
  el("windowLabel").textContent = state.window;
  el("commentaryText").textContent = state.commentary;
  el("timestampLabel").textContent = `Last pulse: ${new Date().toLocaleString()}`;
  el("trendList").innerHTML = state.trends.map(([name, status]) => `<li><strong>${name}</strong> ${status}</li>`).join("");
  const hue = Math.max(0, 140 - state.gwei);
  wheel.style.filter = `hue-rotate(${hue}deg) saturate(${state.gwei > 60 ? 1.2 : 0.9})`;
}
function spin() { renderState(pickState()); }
el("spinBtn").addEventListener("click", spin);
el("refreshBtn").addEventListener("click", spin);
spin();
setInterval(spin, 22000);
