const state = { mode: "content", type: "all" };

const movieSelect = document.getElementById("movie-select");
const userSelectCF = document.getElementById("user-select-cf");
const userSelectSVD = document.getElementById("user-select-svd");
const resultsGrid = document.getElementById("results-grid");
const resultsTitle = document.getElementById("results-title");
const resultsMeta = document.getElementById("results-meta");
const userHistory = document.getElementById("user-history");

const MODE_LABELS = {
  content: "Content-Based Recommendations",
  collaborative: "Collaborative Filtering Recommendations",
  svd: "Matrix Factorization (SVD) Recommendations",
};

const TYPE_LABELS = { all: "movies & series", movie: "movies only", series: "web series only" };

// ---- Tab switching ----
document.querySelectorAll(".tab").forEach((tab) => {
  tab.addEventListener("click", () => {
    document.querySelectorAll(".tab").forEach((t) => t.classList.remove("active"));
    document.querySelectorAll(".mode-panel").forEach((p) => p.classList.remove("active"));
    tab.classList.add("active");
    state.mode = tab.dataset.mode;
    document.getElementById(`panel-${state.mode}`).classList.add("active");
    resultsTitle.textContent = "Recommendations";
    resultsMeta.textContent = "";
    userHistory.innerHTML = "";
    resultsGrid.innerHTML = `<p class="placeholder">Hit the button to generate recommendations.</p>`;
  });
});

// ---- Type filter switching (All / Movies / Web Series) ----
document.querySelectorAll(".type-btn").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".type-btn").forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    state.type = btn.dataset.type;
  });
});

// ---- Populate dropdowns ----
async function init() {
  const movies = await fetch("/api/movies").then((r) => r.json());
  const sorted = movies.slice().sort((a, b) => a.title.localeCompare(b.title));

  const movieGroup = document.createElement("optgroup");
  movieGroup.label = "Movies";
  const seriesGroup = document.createElement("optgroup");
  seriesGroup.label = "Web Series";

  sorted.forEach((m) => {
    const opt = document.createElement("option");
    opt.value = m.title;
    opt.textContent = m.title;
    (m.type === "Series" ? seriesGroup : movieGroup).appendChild(opt);
  });
  movieSelect.appendChild(movieGroup);
  movieSelect.appendChild(seriesGroup);

  const users = await fetch("/api/users").then((r) => r.json());
  window.__userNames = {};
  [userSelectCF, userSelectSVD].forEach((sel) => {
    users.forEach((u) => {
      window.__userNames[u.userId] = u.name;
      const opt = document.createElement("option");
      opt.value = u.userId;
      opt.textContent = u.name;
      sel.appendChild(opt);
    });
  });
}
init();

// ---- Rendering ----
function renderResults(results) {
  resultsGrid.innerHTML = "";
  if (!Array.isArray(results) || results.length === 0) {
    resultsGrid.innerHTML = `<p class="placeholder">No recommendations found for this filter — try "All" instead.</p>`;
    return;
  }
  const maxScore = Math.max(...results.map((r) => r.score), 0.0001);
  results.forEach((item, i) => {
    const pct = Math.max(4, Math.round((Math.max(item.score, 0) / maxScore) * 100));
    const badgeClass = item.type === "Series" ? "series" : "movie";
    const card = document.createElement("div");
    card.className = "movie-card";
    card.innerHTML = `
      <div class="rank">#${i + 1}</div>
      <h3>${item.title}<span class="type-badge ${badgeClass}">${item.type}</span></h3>
      <div class="genres">${item.genres}</div>
      <div class="score-bar"><div class="score-bar-fill" style="width:${pct}%"></div></div>
      <div class="score-label">match score: ${item.score}</div>
    `;
    resultsGrid.appendChild(card);
  });
}

function renderError(msg) {
  resultsGrid.innerHTML = `<p class="placeholder">${msg}</p>`;
}

function nameFor(userId) {
  return (window.__userNames && window.__userNames[userId]) || `User #${userId}`;
}

async function showUserHistory(userId) {
  const rated = await fetch(`/api/user/${userId}/ratings`).then((r) => r.json());
  if (!rated.length) { userHistory.innerHTML = ""; return; }
  const top = rated.slice(0, 5).map((m) => `${m.title} (${m.rating}★)`).join(", ");
  userHistory.innerHTML = `<strong>${nameFor(userId)}</strong> previously rated highly: ${top}`;
}

// ---- Button actions ----
document.getElementById("btn-content").addEventListener("click", async () => {
  const title = movieSelect.value;
  resultsTitle.textContent = MODE_LABELS.content;
  resultsMeta.textContent = `similar to "${title}" · ${TYPE_LABELS[state.type]}`;
  userHistory.innerHTML = "";
  resultsGrid.innerHTML = `<p class="placeholder">Loading…</p>`;
  const data = await fetch(`/api/recommend/content?title=${encodeURIComponent(title)}&type=${state.type}`).then((r) => r.json());
  if (data.error) return renderError(data.error);
  renderResults(data);
});

document.getElementById("btn-collaborative").addEventListener("click", async () => {
  const userId = userSelectCF.value;
  resultsTitle.textContent = MODE_LABELS.collaborative;
  resultsMeta.textContent = `for ${nameFor(userId)} · ${TYPE_LABELS[state.type]}`;
  userHistory.innerHTML = "";
  resultsGrid.innerHTML = `<p class="placeholder">Loading…</p>`;
  await showUserHistory(userId);
  const data = await fetch(`/api/recommend/collaborative?user_id=${userId}&type=${state.type}`).then((r) => r.json());
  if (data.error) return renderError(data.error);
  renderResults(data);
});

document.getElementById("btn-svd").addEventListener("click", async () => {
  const userId = userSelectSVD.value;
  resultsTitle.textContent = MODE_LABELS.svd;
  resultsMeta.textContent = `for ${nameFor(userId)} · ${TYPE_LABELS[state.type]}`;
  resultsGrid.innerHTML = `<p class="placeholder">Loading…</p>`;
  await showUserHistory(userId);
  const data = await fetch(`/api/recommend/svd?user_id=${userId}&type=${state.type}`).then((r) => r.json());
  if (data.error) return renderError(data.error);
  renderResults(data);
});
