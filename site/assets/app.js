(function () {
  "use strict";

  const STATS = [
    { key: "str", label: "STR", full: "Strength (Athletics)" },
    { key: "dex", label: "DEX", full: "Dexterity (AC, Initiative, Stealth)" },
    { key: "con", label: "CON", full: "Constitution (HP, Concentration)" },
    { key: "int", label: "INT", full: "Intelligence (Arcana, Investigation)" },
    { key: "wis", label: "WIS", full: "Wisdom (Perception, Insight)" },
    { key: "cha", label: "CHA", full: "Charisma (Persuasion, Deception)" }
  ];

  const COST_TABLE = { 8: 0, 9: 1, 10: 2, 11: 3, 12: 4, 13: 5, 14: 7, 15: 9 };

  const PRESETS = {
    standard_array: { name: "Standard Array (15/14/13/12/10/8)", base: { str: 15, dex: 14, con: 13, int: 12, wis: 10, cha: 8 }, bonus: { str: 0, dex: 0, con: 0, int: 0, wis: 0, cha: 0 } },
    paladin:   { name: "Paladin (+2 STR, +1 CHA)", base: { str: 15, dex: 10, con: 14, int: 8, wis: 10, cha: 15 }, bonus: { str: 2, dex: 0, con: 0, int: 0, wis: 0, cha: 1 } },
    wizard:    { name: "Wizard (+2 INT, +1 CON)", base: { str: 8, dex: 14, con: 14, int: 15, wis: 12, cha: 8 }, bonus: { str: 0, dex: 0, con: 1, int: 2, wis: 0, cha: 0 } },
    fighter:   { name: "Fighter (+2 STR, +1 CON)", base: { str: 15, dex: 12, con: 15, int: 8, wis: 12, cha: 8 }, bonus: { str: 2, dex: 0, con: 1, int: 0, wis: 0, cha: 0 } },
    rogue:     { name: "Rogue (+2 DEX, +1 CON)", base: { str: 8, dex: 15, con: 14, int: 12, wis: 12, cha: 10 }, bonus: { str: 0, dex: 2, con: 1, int: 0, wis: 0, cha: 0 } },
    cleric:    { name: "Cleric (+2 WIS, +1 CON)", base: { str: 14, dex: 10, con: 14, int: 8, wis: 15, cha: 10 }, bonus: { str: 0, dex: 0, con: 1, int: 0, wis: 2, cha: 0 } },
    bard:      { name: "Bard (+2 CHA, +1 DEX)", base: { str: 8, dex: 14, con: 14, int: 10, wis: 10, cha: 15 }, bonus: { str: 0, dex: 1, con: 0, int: 0, wis: 0, cha: 2 } },
    barbarian: { name: "Barbarian (+2 STR, +1 CON)", base: { str: 15, dex: 14, con: 15, int: 8, wis: 10, cha: 8 }, bonus: { str: 2, dex: 0, con: 1, int: 0, wis: 0, cha: 0 } },
    warlock:   { name: "Warlock (+2 CHA, +1 CON)", base: { str: 8, dex: 14, con: 14, int: 10, wis: 10, cha: 15 }, bonus: { str: 0, dex: 0, con: 1, int: 0, wis: 0, cha: 2 } },
    sorcerer:  { name: "Sorcerer (+2 CHA, +1 CON)", base: { str: 8, dex: 14, con: 14, int: 10, wis: 10, cha: 15 }, bonus: { str: 0, dex: 0, con: 1, int: 0, wis: 0, cha: 2 } },
    ranger:    { name: "Ranger (+2 DEX, +1 WIS)", base: { str: 8, dex: 15, con: 14, int: 10, wis: 15, cha: 8 }, bonus: { str: 0, dex: 2, con: 0, int: 0, wis: 1, cha: 0 } },
    monk:      { name: "Monk (+2 DEX, +1 WIS)", base: { str: 8, dex: 15, con: 14, int: 8, wis: 15, cha: 10 }, bonus: { str: 0, dex: 2, con: 0, int: 0, wis: 1, cha: 0 } },
    druid:     { name: "Druid (+2 WIS, +1 CON)", base: { str: 8, dex: 14, con: 14, int: 10, wis: 15, cha: 10 }, bonus: { str: 0, dex: 0, con: 1, int: 0, wis: 2, cha: 0 } }
  };

  let state = {
    budget: 27,
    ruleset: "2024",
    base: { str: 15, dex: 14, con: 13, int: 12, wis: 10, cha: 8 },
    bonus: { str: 0, dex: 0, con: 0, int: 0, wis: 0, cha: 0 }
  };

  function mod(score) {
    return Math.floor((score - 10) / 2);
  }

  function fmtMod(m) {
    return m >= 0 ? "+" + m : String(m);
  }

  function spentPoints() {
    return STATS.reduce((acc, s) => acc + (COST_TABLE[state.base[s.key]] || 0), 0);
  }

  function totalBonusPoints() {
    return STATS.reduce((acc, s) => acc + (state.bonus[s.key] || 0), 0);
  }

  function loadFromQuery() {
    const p = new URLSearchParams(window.location.search);
    if (p.has("budget")) {
      const b = parseInt(p.get("budget"), 10);
      if ([24, 27, 30, 32].includes(b)) state.budget = b;
    }
    if (p.has("mode") && ["2024", "5e", "custom"].includes(p.get("mode"))) {
      state.ruleset = p.get("mode");
    }
    STATS.forEach((s) => {
      const v = parseInt(p.get(s.key), 10);
      if (v >= 8 && v <= 15) state.base[s.key] = v;
      const bv = parseInt(p.get("b" + s.key), 10);
      if (bv >= 0 && bv <= 3) state.bonus[s.key] = bv;
    });
  }

  function buildShareUrl() {
    const p = new URLSearchParams();
    p.set("mode", state.ruleset);
    if (state.budget !== 27) p.set("budget", String(state.budget));
    STATS.forEach((s) => {
      p.set(s.key, String(state.base[s.key]));
      if (state.bonus[s.key] > 0) p.set("b" + s.key, String(state.bonus[s.key]));
    });
    return window.location.origin + window.location.pathname + "?" + p.toString();
  }

  function render() {
    const tbody = document.getElementById("calc-rows");
    if (!tbody) return;
    const spent = spentPoints();
    const rem = state.budget - spent;
    const remEl = document.getElementById("points-remaining");
    remEl.textContent = `${rem} / ${state.budget}`;
    remEl.className = "budget-num" + (rem < 0 ? " over" : "");

    const budgetSel = document.getElementById("budget-select");
    if (budgetSel) budgetSel.value = String(state.budget);
    const rulesetSel = document.getElementById("ruleset-select");
    if (rulesetSel) rulesetSel.value = state.ruleset;

    tbody.innerHTML = "";
    STATS.forEach((s) => {
      const b = state.base[s.key];
      const bon = state.bonus[s.key];
      const tot = b + bon;
      const m = mod(tot);
      const cost = COST_TABLE[b];
      const nextCost = b < 15 ? COST_TABLE[b + 1] - cost : 99;

      const tr = document.createElement("tr");
      tr.innerHTML = `
        <td>
          <span class="stat-name">${s.label}</span>
          <span class="stat-sub">${s.full}</span>
        </td>
        <td>
          <div class="stepper">
            <button type="button" aria-label="Decrease ${s.label}" data-act="dec" data-stat="${s.key}" ${b <= 8 ? "disabled" : ""}>-</button>
            <span class="base-val">${b}</span>
            <button type="button" aria-label="Increase ${s.label}" data-act="inc" data-stat="${s.key}" ${b >= 15 || (rem < nextCost && state.ruleset !== "custom") ? "disabled" : ""}>+</button>
          </div>
        </td>
        <td>
          <select aria-label="${s.label} bonus" data-bon="${s.key}">
            <option value="0" ${bon === 0 ? "selected" : ""}>+0</option>
            <option value="1" ${bon === 1 ? "selected" : ""}>+1</option>
            <option value="2" ${bon === 2 ? "selected" : ""}>+2</option>
            <option value="3" ${bon === 3 ? "selected" : ""}>+3</option>
          </select>
        </td>
        <td>${cost} pts</td>
        <td><span class="total-badge">${tot}</span></td>
        <td><span class="mod-badge ${m >= 0 ? "mod-pos" : "mod-neg"}">${fmtMod(m)}</span></td>
      `;
      tbody.appendChild(tr);
    });

    const bonusSum = totalBonusPoints();
    const statusEl = document.getElementById("calc-status");
    if (rem < 0) {
      statusEl.textContent = `Over budget by ${Math.abs(rem)} points.`;
      statusEl.className = "status-msg warn";
    } else if (state.ruleset !== "custom" && bonusSum > 3) {
      statusEl.textContent = `Standard ${state.ruleset} allows +3 total Origin/Racial bonuses (+2/+1 or +1/+1/+1). Currently +${bonusSum}.`;
      statusEl.className = "status-msg warn";
    } else if (rem === 0) {
      statusEl.textContent = `Legal ${state.budget}-point array ready (${bonusSum === 3 ? "+3 ASI applied" : "no ASI selected yet"}).`;
      statusEl.className = "status-msg ok";
    } else {
      statusEl.textContent = `${rem} points left to spend.`;
      statusEl.className = "status-msg";
    }
  }

  document.addEventListener("DOMContentLoaded", () => {
    const tbody = document.getElementById("calc-rows");
    if (!tbody) return;

    loadFromQuery();
    render();

    tbody.addEventListener("click", (e) => {
      const btn = e.target.closest("button[data-act]");
      if (!btn) return;
      const k = btn.dataset.stat;
      if (btn.dataset.act === "inc" && state.base[k] < 15) state.base[k]++;
      if (btn.dataset.act === "dec" && state.base[k] > 8) state.base[k]--;
      render();
    });

    tbody.addEventListener("change", (e) => {
      const sel = e.target.closest("select[data-bon]");
      if (!sel) return;
      state.bonus[sel.dataset.bon] = parseInt(sel.value, 10) || 0;
      render();
    });

    document.getElementById("preset-select")?.addEventListener("change", (e) => {
      const p = PRESETS[e.target.value];
      if (!p) return;
      state.base = { ...p.base };
      state.bonus = { ...p.bonus };
      render();
    });

    document.getElementById("budget-select")?.addEventListener("change", (e) => {
      state.budget = parseInt(e.target.value, 10) || 27;
      render();
    });

    document.getElementById("ruleset-select")?.addEventListener("change", (e) => {
      state.ruleset = e.target.value;
      render();
    });

    document.getElementById("btn-reset")?.addEventListener("click", () => {
      state.base = { str: 8, dex: 8, con: 8, int: 8, wis: 8, cha: 8 };
      state.bonus = { str: 0, dex: 0, con: 0, int: 0, wis: 0, cha: 0 };
      render();
    });

    document.getElementById("btn-copy-text")?.addEventListener("click", () => {
      const lines = STATS.map((s) => {
        const tot = state.base[s.key] + state.bonus[s.key];
        return `${s.label}: ${tot} (${fmtMod(mod(tot))}) [Base ${state.base[s.key]}${state.bonus[s.key] ? " +" + state.bonus[s.key] : ""}]`;
      });
      const text = `D&D ${state.ruleset} Point Buy (${spentPoints()}/${state.budget} pts)\n` + lines.join(" | ") + `\nBuild Link: ${buildShareUrl()}`;
      navigator.clipboard?.writeText(text);
      const st = document.getElementById("calc-status");
      st.textContent = "Copied character array & share link to clipboard!";
      st.className = "status-msg ok";
    });

    document.getElementById("btn-copy-link")?.addEventListener("click", () => {
      const url = buildShareUrl();
      history.replaceState(null, "", url);
      navigator.clipboard?.writeText(url);
      const st = document.getElementById("calc-status");
      st.textContent = "Copied shareable build URL!";
      st.className = "status-msg ok";
    });
  });
})();
