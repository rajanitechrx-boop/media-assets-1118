import { VERIFIED_CARDS } from "./cards.js";
import { rankCards } from "./scoring.js";

export const REVIEWED = "7 Dec 2026";
const inr = (n) => "₹" + Math.round(n).toLocaleString("en-IN");

const GRAD = {
  "ixigo-au-visa": ["#e8590c", "#9a4a0b", "#0f172a"],
  "scapia-federal": ["#e11d48", "#86198f", "#0f172a"],
  "idfc-first-wow-black": ["#18181b", "#404040", "#78350f"],
  "idfc-first-wow": ["#991b1b", "#881337", "#0b0b14"],
  "niyo-global-sbm": ["#1d4ed8", "#3730a3", "#0f172a"],
  "idfc-first-mayura": ["#065f46", "#134e4a", "#020617"],
  "rbl-world-safari": ["#075985", "#1e3a8a", "#020617"],
  "yes-uni-nxtwave": ["#6d28d9", "#581c87", "#020617"],
  "au-zenith-plus": ["#1e293b", "#18181b", "#022c22"],
  "bobcard-etihad-premium": ["#b45309", "#713f12", "#020617"],
  "idfc-first-ashva": ["#7c2d12", "#431407", "#020617"],
  "hdfc-regalia-gold": ["#1e3a8a", "#172554", "#020617"],
};

export function h(tag, attrs, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v === false || v == null) continue;
    if (k === "class") e.className = v;
    else if (k.startsWith("on")) e.addEventListener(k.slice(2), v);
    else e.setAttribute(k, v === true ? "" : v);
  }
  for (const kid of kids.flat()) {
    if (kid == null || kid === false) continue;
    e.append(kid.nodeType ? kid : document.createTextNode(String(kid)));
  }
  return e;
}


const THEMES = [["navy", "Navy and amber"], ["indigo", "Indigo and lime"], ["lavender", "Lavender and lime"]];
export function currentTheme() {
  const q = new URLSearchParams(location.search).get("theme");
  let t = THEMES.some((x) => x[0] === q) ? q : null;
  try { if (t) sessionStorage.setItem("nrs_theme", t); else t = sessionStorage.getItem("nrs_theme"); } catch (e) {}
  return THEMES.some((x) => x[0] === t) ? t : "navy";
}
export function mountThemes() {
  const nav = document.querySelector("header .nav");
  if (!nav || nav.querySelector(".themes")) return;
  const wrap = h("div", { class: "themes", role: "group", "aria-label": "Colour theme" });
  const paint = () => {
    const t = currentTheme();
    document.documentElement.setAttribute("data-theme", t);
    [...wrap.children].forEach((b) => b.classList.toggle("on", b.dataset.t === t));
  };
  THEMES.forEach(([k, label]) => wrap.append(h("button", { type: "button", "data-t": k, title: label, "aria-label": label, onclick: () => { try { sessionStorage.setItem("nrs_theme", k); } catch (e) {} const u = new URL(location.href); u.searchParams.set("theme", k); history.replaceState(null, "", u); paint(); } })));
  nav.append(wrap); paint();
}

export function utm() {
  const p = new URLSearchParams(location.search);
  let s = {};
  try { s = JSON.parse(sessionStorage.getItem("nrs_utm") || "{}"); } catch (e) {}
  for (const k of ["utm_source", "utm_campaign", "utm_medium"]) {
    const v = p.get(k);
    if (v) s[k] = v.slice(0, 60).replace(/[^\w\-.]/g, "");
  }
  try { sessionStorage.setItem("nrs_utm", JSON.stringify(s)); } catch (e) {}
  return s;
}

export function goUrl(card) {
  const u = utm();
  const q = new URLSearchParams(u).toString();
  return "/go/" + card.affiliateUrl.split("/go/")[1] + (q ? "?" + q : "");
}

export function cardVisual(card) {
  const g = GRAD[card.slug] || ["#13294b", "#0b1f3a", "#07152a"];
  const v = h("div", { class: "vis" },
    h("div", {}, h("small", {}, card.bank)),
    h("div", { class: "chip" }),
    h("div", {}, h("strong", {}, card.name), h("br"), h("small", {}, card.network)));
  v.style.background = `linear-gradient(135deg, ${g[0]}, ${g[1]} 55%, ${g[2]})`;
  return v;
}

function feeText(c) {
  if (c.annualFee === 0) return "Lifetime free";
  const g = Math.round(c.annualFee * 1.18);
  return `${inr(g)}/yr incl. GST` + (c.feeWaiverSpend ? ` (waived on ${inr(c.feeWaiverSpend)} yearly spend)` : "");
}
function loungeText(c) {
  const d = c.domesticLoungesYr === 999 ? "Unlimited" : c.domesticLoungesYr;
  return `${d} domestic, ${c.intlLoungesYr} international lounge visits/yr`;
}

export function applyBtn(c) {
  return h("a", { class: "btn b1", href: goUrl(c), rel: "nofollow noopener", target: "_blank" }, "See official card page");
}

function resultView(ranked, input, onReset) {
  const best = ranked[0];
  const runner = ranked[1] || null;
  const c = best.card, vb = best.valueBreakdown;

  const scapia = ranked.find((r) => r.card.slug === "scapia-federal");
  const scapiaWarn =
    scapia && best.card.slug !== "scapia-federal" && !scapia.valueBreakdown.loungeUnlockedByUserSpend &&
    input.primaryGoal !== "fd_backed"
      ? h("div", { class: "warnbox" }, "Why not Scapia? Its lounge access needs ₹20,000 spend in the previous billing cycle (Feb 2026 change), and you picked a lower monthly spend. It has no international lounges either.")
      : null;

  const math = h("table", { class: "math" },
    h("tr", {}, h("td", {}, "Forex saved vs a standard card (3.5% + GST)"), h("td", { class: "pos" }, "+ " + inr(vb.annualForexSavings))),
    h("tr", {}, h("td", {}, `Lounge value (~${vb.estimatedDomesticVisitsUsed} domestic + ~${vb.estimatedIntlVisitsUsed} intl visits)`), h("td", { class: "pos" }, "+ " + inr(vb.estimatedLoungeValue))),
    h("tr", {}, h("td", {}, "Annual fee incl. GST"), h("td", { class: "neg" }, "− " + inr(vb.annualFeeWithGst))),
    h("tr", { class: "tot" }, h("td", {}, "Estimated net gain per year"), h("td", { class: vb.netAnnualValue >= 0 ? "pos" : "neg" }, inr(vb.netAnnualValue))));

  const runnerEl = runner
    ? h("details", { class: "alt" },
        h("summary", {}, "Close runner-up: " + runner.card.name + " (" + runner.matchScore + "% match)"),
        h("p", { class: "note" }, `${feeText(runner.card)}. ${loungeText(runner.card)}. Estimated net gain ${inr(runner.valueBreakdown.netAnnualValue)}/yr.`),
        h("ul", { class: "why" }, runner.whyItFits.map((w) => h("li", {}, w))),
        h("p", { style: "margin-top:12px" }, applyBtn(runner.card)))
    : null;

  return h("div", { class: "panel" },
    h("div", { class: "res" },
      h("div", {}, cardVisual(c)),
      h("div", {},
        h("span", { class: "match" }, best.matchScore + "% match"),
        h("h2", { style: "margin-top:8px" }, "Your best card: " + c.name),
        h("p", { class: "sub" }, `${feeText(c)}. ${loungeText(c)}.`),
        math,
        h("h3", { style: "margin-top:18px;color:var(--head)" }, "Why this fits you"),
        h("ul", { class: "why" }, best.whyItFits.map((w) => h("li", {}, w))),
        h("div", { class: "catch" }, h("h3", {}, "The catch (read before applying)"),
          h("ul", {}, best.personalizedCatches.map((w) => h("li", {}, w)))),
        scapiaWarn,
        h("div", { class: "row", style: "justify-content:flex-start;flex-wrap:wrap" },
          applyBtn(c), h("button", { class: "btn b2", onclick: onReset }, "Start again")),
        h("p", { class: "note" }, `Rankings are rule-based, not paid. We have no affiliate links today; the button opens the bank or issuer page. Figures are estimates from your answers; data reviewed ${REVIEWED}. Verify fees, spend rules and eligibility on the bank site before applying. Not financial advice.`))),
    runnerEl);
}

const GOALS = [
  ["both_travel", "Both 0% forex and airport lounges", "One card for overseas trips and lounges"],
  ["zero_forex", "Strict 0% forex markup", "Save about 4.13% on every overseas spend"],
  ["lounge_access", "Maximum airport lounge access", "Domestic and international lounges, low spend friction"],
  ["fd_backed", "FD-backed, no CIBIL needed", "NRI, student or new to credit: approval against an FD"],
];
const TRAVEL = [
  ["intl_occasional", "1-2 international trips a year", "Occasional overseas holidays plus domestic flights"],
  ["intl_frequent", "3+ international trips a year", "Heavy overseas spending and frequent layovers"],
  ["domestic_frequent", "Frequent domestic flyer (5+ trips)", "Mostly flying inside India"],
  ["domestic_occasional", "1-4 domestic trips a year", "Light travel, a zero-fuss free backup card"],
];
const SPEND = [["under_15k", "Under ₹15,000/mo"], ["15k_to_35k", "₹15,000 - ₹35,000/mo"], ["35k_to_75k", "₹35,000 - ₹75,000/mo"], ["above_75k", "₹75,000+/mo"]];
const FEES = [["ltf_only", "Lifetime free only (₹0)", "Never pay an annual fee"], ["mid_fee_ok", "Up to ₹3,500 a year is fine", "If the savings beat the fee"], ["premium_ok", "Premium (₹5,000+) is fine", "For heavy lounge and forex use"]];
const PROFILES = [
  ["resident_good_cibil", "Indian resident (salaried or self-employed)", "Good CIBIL, Indian income proof"],
  ["nri_abroad", "NRI living outside India", "We show cards NRIs can realistically get"],
  ["student_or_no_cibil", "Student or low/no CIBIL score", "We show FD-backed cards only"],
];

export function mountQuiz(root) {
  mountThemes();
  utm();
  const s = { step: 1, input: { primaryGoal: null, travelFrequency: null, monthlySpendBand: "15k_to_35k", feePreference: "ltf_only", applicantProfile: "resident_good_cibil", annualIntlSpend: 150000 } };
  const u = utm();
  s.input.utmSource = u.utm_source; s.input.utmCampaign = u.utm_campaign;

  function pick(list, key, onPick) {
    return h("div", { class: "opts" }, list.map(([v, t, d]) =>
      h("button", { type: "button", class: "opt" + (s.input[key] === v ? " sel" : ""), onclick: () => { s.input[key] = v; onPick && onPick(); } },
        h("b", {}, t), d ? h("span", {}, d) : null)));
  }
  function chips(list, key) {
    return h("div", { class: "opts two" }, list.map(([v, t, d]) =>
      h("button", { type: "button", class: "opt" + (s.input[key] === v ? " sel" : ""), onclick: () => { s.input[key] = v; render(); } },
        h("b", {}, t), d ? h("span", {}, d) : null)));
  }
  function reset() { s.step = 1; s.input.primaryGoal = null; s.input.travelFrequency = null; render(); window.scrollTo({ top: root.offsetTop - 80, behavior: "smooth" }); }

  function render() {
    root.replaceChildren();
    if (s.step === 5) {
      const ranked = rankCards(VERIFIED_CARDS, s.input);
      root.append(resultView(ranked, s.input, reset));
      return;
    }
    const prog = h("div", { class: "prog" }, [1, 2, 3, 4].map((n) => h("i", { class: n <= s.step ? "on" : "" })));
    let body;
    if (s.step === 1) body = [h("div", { class: "q" }, "What do you want from the card?"), h("p", { class: "sub" }, "Pick one. We never ask for your phone, PAN or email."), pick(GOALS, "primaryGoal", () => { s.step = 2; render(); })];
    if (s.step === 2) body = [h("div", { class: "q" }, "How do you travel?"), pick(TRAVEL, "travelFrequency", () => { s.step = 3; render(); })];
    if (s.step === 3) body = [
      h("div", { class: "q" }, "Monthly spend and fee comfort"),
      h("p", { class: "sub" }, "We check real bank spend rules (like Scapia's ₹20,000 a month) so you do not pick a card whose lounges stay locked."),
      h("span", { class: "lab" }, "Typical monthly spend on this card"), chips(SPEND.map(([v, t]) => [v, t]), "monthlySpendBand"),
      h("span", { class: "lab" }, "Annual fee preference"), chips(FEES, "feePreference")];
    if (s.step === 4) {
      const rv = h("span", { class: "rv" }, inr(s.input.annualIntlSpend) + " / yr");
      const range = h("input", { type: "range", min: 25000, max: 1000000, step: 25000, value: s.input.annualIntlSpend, "aria-label": "Yearly overseas spend" });
      range.addEventListener("input", () => { s.input.annualIntlSpend = Number(range.value); rv.textContent = inr(s.input.annualIntlSpend) + " / yr"; });
      body = [h("div", { class: "q" }, "Last step: your profile and overseas spend"),
        h("span", { class: "lab" }, "Who is applying?"), pick(PROFILES, "applicantProfile", render),
        h("span", { class: "lab" }, "Yearly spend outside India (card, hotels, online in USD)"), rv, range,
        h("div", { style: "display:flex;justify-content:space-between;font-size:12px;color:#5b6b82" }, h("span", {}, "₹25K"), h("span", {}, "₹2.5L"), h("span", {}, "₹5L"), h("span", {}, "₹10L"))];
    }
    const canNext = (s.step === 1 && s.input.primaryGoal) || (s.step === 2 && s.input.travelFrequency) || s.step >= 3;
    const nav = h("div", { class: "row" },
      s.step > 1 ? h("button", { class: "btn b2", onclick: () => { s.step--; render(); } }, "Back") : h("span"),
      s.step >= 3 ? h("button", { class: "btn b1", onclick: () => { s.step = s.step === 3 ? 4 : 5; render(); if (s.step === 5) window.scrollTo({ top: root.offsetTop - 80, behavior: "smooth" }); } }, s.step === 3 ? "Next" : "Show my best card") : (s.step === 2 || s.step === 1) && canNext ? h("button", { class: "btn b1", onclick: () => { s.step++; render(); } }, "Next") : h("span"));
    root.append(h("div", { class: "panel" }, h("div", { class: "qn" }, `Question ${s.step} of 4`), prog, body, nav));
  }
  render();
}

export function mountDirectory(root, countEl) {
  mountThemes();
  utm();
  const FILTERS = [
    ["all", "All cards", () => true],
    ["lifetime-free", "Lifetime free", (c) => c.annualFee === 0],
    ["zero-forex", "Zero forex", (c) => c.forexMarkupPct === 0],
    ["low-forex", "Forex 2% or less", (c) => c.forexMarkupPct <= 2],
    ["nri", "NRI friendly", (c) => c.nriEligible],
    ["fd-backed", "FD-backed", (c) => c.cardType === "fd_backed"],
    ["intl-lounge", "International lounges", (c) => c.intlLoungesYr > 0],
    ["domestic-lounge", "Domestic lounges", (c) => c.domesticLoungesYr > 0],
    ["railway-lounge", "Railway lounges", (c) => c.railwayLoungesYr > 0],
    ["premium", "Premium (₹3,500+ fee)", (c) => c.annualFee > 3500],
  ];
  const fromHash = () => { const k = location.hash.slice(1); return FILTERS.some((f) => f[0] === k) ? k : "all"; };
  let cur = fromHash();
  window.addEventListener("hashchange", () => { cur = fromHash(); render(); });
  const bar = h("div", { class: "filters" });
  const grid = h("div", { class: "cg" });
  root.append(bar, grid);
  function render() {
    bar.replaceChildren(...FILTERS.map(([k, t]) => h("button", { class: "f" + (cur === k ? " on" : ""), onclick: () => { cur = k; history.replaceState(null, "", k === "all" ? location.pathname + location.search : "#" + k); render(); } }, t)));
    const f = FILTERS.find((x) => x[0] === cur)[2];
    const list = VERIFIED_CARDS.filter(f);
    if (countEl) countEl.textContent = `${list.length} of ${VERIFIED_CARDS.length} cards`;
    grid.replaceChildren(...list.map((c) =>
      h("div", { class: "cc" }, cardVisual(c),
        h("h3", {}, c.name),
        h("div", { class: "meta" }, `${feeText(c)} | ${c.forexMarkupPct}% forex markup`),
        h("div", { class: "meta" }, loungeText(c)),
        h("p", { class: "meta" }, c.loungeRuleSummary),
        h("ul", {}, c.catches.slice(0, 2).map((x) => h("li", {}, x))),
        h("div", {}, applyBtn(c)))));
  }
  render();
}
