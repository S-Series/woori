/* 2026년 기준 요율 (구현 시점에 웹에서 확인한 값) */
const RATE = {
  pension: 0.0475,          // 국민연금 근로자 부담 (전체 9.5%)
  pensionMin: 410000,       // 기준소득월액 하한 (2026.7~)
  pensionMax: 6590000,      // 기준소득월액 상한 (2026.7~)
  health: 0.03595,          // 건강보험 근로자 부담 (전체 7.19%)
  ltc: 0.1314,              // 장기요양: 건강보험료의 13.14%
  employment: 0.009,        // 고용보험 근로자 부담
  localTax: 0.1,            // 지방소득세: 소득세의 10%
  personalDeduction: 1500000,
  standardCredit: 130000,
};

const BRACKETS = [ // [과세표준 상한, 세율, 누진공제]
  [14000000, 0.06, 0],
  [50000000, 0.15, 1260000],
  [88000000, 0.24, 5760000],
  [150000000, 0.35, 15440000],
  [300000000, 0.38, 19940000],
  [500000000, 0.40, 25940000],
  [1000000000, 0.42, 35940000],
  [Infinity, 0.45, 65940000],
];

const floor10 = (n) => Math.floor(n / 10) * 10;
const won = (n) => Math.round(n).toLocaleString("ko-KR");

function earnedIncomeDeduction(g) {
  let d;
  if (g <= 5e6) d = g * 0.7;
  else if (g <= 15e6) d = 3.5e6 + (g - 5e6) * 0.4;
  else if (g <= 45e6) d = 7.5e6 + (g - 15e6) * 0.15;
  else if (g <= 1e8) d = 12e6 + (g - 45e6) * 0.05;
  else d = 14.75e6 + (g - 1e8) * 0.02;
  return Math.min(d, 20e6);
}

function bracketTax(base) {
  for (const [max, rate, sub] of BRACKETS) if (base <= max) return base * rate - sub;
  return 0;
}

function earnedTaxCreditLimit(g) {
  if (g <= 33e6) return 740000;
  if (g <= 70e6) return Math.max(660000, 740000 - (g - 33e6) * 0.008);
  if (g <= 120e6) return Math.max(500000, 660000 - (g - 70e6) * 0.5);
  return Math.max(200000, 500000 - (g - 120e6) * 0.5);
}

function childCredit(n) {
  if (n <= 0) return 0;
  if (n === 1) return 250000;
  if (n === 2) return 550000;
  return 550000 + (n - 2) * 400000;
}

/** 순수 계산 함수. 금액 단위: 원 */
function calculate({ salaryMan, nontaxMan, family, kids }) {
  const annual = salaryMan * 10000;
  const monthly = annual / 12;
  const nontax = Math.min(nontaxMan * 10000, monthly);
  const taxable = Math.max(0, monthly - nontax);

  const pensionBase = taxable === 0 ? 0 : Math.min(Math.max(taxable, RATE.pensionMin), RATE.pensionMax);
  const pension = floor10(pensionBase * RATE.pension);
  const health = floor10(taxable * RATE.health);
  const ltc = floor10(health * RATE.ltc);
  const employment = floor10(taxable * RATE.employment);

  const gross = taxable * 12; // 총급여(비과세 제외)
  const insuranceYear = (pension + health + ltc + employment) * 12;
  const base = Math.max(
    0,
    gross - earnedIncomeDeduction(gross) - RATE.personalDeduction * family - insuranceYear
  );
  const computed = bracketTax(base);
  const earnedCredit = Math.min(
    computed <= 1300000 ? computed * 0.55 : 715000 + (computed - 1300000) * 0.3,
    earnedTaxCreditLimit(gross)
  );
  const decided = Math.max(0, computed - earnedCredit - childCredit(kids) - RATE.standardCredit);
  const incomeTax = floor10(decided / 12);
  const localTax = floor10(incomeTax * RATE.localTax);

  const deductions = pension + health + ltc + employment + incomeTax + localTax;
  const net = monthly - deductions;
  return { annual, monthly, nontax, pension, health, ltc, employment, incomeTax, localTax, deductions, net };
}

/* ---------- 화면 ---------- */
const STORE_KEY = "salary-calc-v1";
const LIMIT = { salary: 999999, nontax: 9999, family: 20, kids: 19 };
const ORDER = ["salary", "nontax", "family", "kids"];
const state = { salary: 0, nontax: 20, family: 1, kids: 0 };
let active = "salary";

try { Object.assign(state, JSON.parse(localStorage.getItem(STORE_KEY)) || {}); } catch (e) { /* 저장값 없음 */ }

const $ = (s) => document.querySelector(s);
const receipt = $("#receipt");

function normalize() {
  for (const k of ORDER) state[k] = Math.max(0, Math.min(LIMIT[k], Math.floor(Number(state[k]) || 0)));
  state.family = Math.max(1, state.family);
  state.kids = Math.min(state.kids, state.family - 1);
}

function render() {
  normalize();
  for (const k of ORDER) $("#v-" + k).textContent = state[k].toLocaleString("ko-KR");
  document.querySelectorAll(".row").forEach((r) => r.classList.toggle("active", r.dataset.field === active));
  try { localStorage.setItem(STORE_KEY, JSON.stringify(state)); } catch (e) { /* 저장 불가 */ }
}

function typeDigit(d) {
  const isCount = active === "family" || active === "kids";
  let next = isCount ? Number(String(state[active] || "") + d) : Number(String(state[active]) + d);
  if (isCount && next > LIMIT[active]) next = Number(d.slice(-1));
  state[active] = Math.min(next, LIMIT[active]);
  render();
}
function backspace() {
  state[active] = Math.floor(state[active] / 10);
  render();
}
function clearAll() {
  Object.assign(state, { salary: 0, nontax: 20, family: 1, kids: 0 });
  active = "salary";
  receipt.hidden = true;
  $("#empty").hidden = false;
  render();
}
function move(step) {
  active = ORDER[(ORDER.indexOf(active) + step + ORDER.length) % ORDER.length];
  render();
}

const line = (n, a, minus) =>
  `<div class="line${minus ? " minus" : ""}"><span class="n">${n}</span><span class="dots"></span><span class="a">${a}</span></div>`;

function printReceipt() {
  normalize();
  if (state.salary <= 0) {
    active = "salary";
    render();
    $("#empty").innerHTML = "연봉이 0원이에요.<br><b>연봉</b>을 입력한 뒤 다시 눌러 주세요.";
    $("#empty").hidden = false;
    receipt.hidden = true;
    return;
  }
  const r = calculate({ salaryMan: state.salary, nontaxMan: state.nontax, family: state.family, kids: state.kids });
  const rate = r.monthly ? ((r.deductions / r.monthly) * 100).toFixed(1) : "0.0";
  receipt.innerHTML = `
    <h2>월 급여 명세서</h2>
    <p class="sub">${state.salary.toLocaleString("ko-KR")}만원 · 가족 ${state.family}명 · 자녀 ${state.kids}명</p>
    <hr>
    ${line("월 급여(세전)", won(r.monthly))}
    ${line("└ 비과세", won(r.nontax))}
    <hr>
    ${line("국민연금", won(r.pension), true)}
    ${line("건강보험", won(r.health), true)}
    ${line("장기요양", won(r.ltc), true)}
    ${line("고용보험", won(r.employment), true)}
    ${line("소득세", won(r.incomeTax), true)}
    ${line("지방소득세", won(r.localTax), true)}
    <hr>
    ${line("공제 합계", won(r.deductions))}
    <div class="meta">공제율 ${rate}% · 연 실수령 ${won(r.net * 12)}원</div>
    <hr>
    <div class="total"><span class="n">월 실수령액</span><span class="a">${won(r.net)}</span></div>
    <p class="note">공식 근사 계산이라 실제 급여명세서와 다를 수 있어요. 퇴직금은 연봉에 포함하지 않았고, 소득세는 간이세액표가 아닌 세율표로 계산했습니다.</p>`;
  $("#empty").hidden = true;
  receipt.hidden = false;
  receipt.classList.remove("print");
  void receipt.offsetWidth; // 애니메이션 재시작
  receipt.classList.add("print");
}

/* 이벤트 */
document.querySelectorAll(".row").forEach((b) =>
  b.addEventListener("click", () => { active = b.dataset.field; render(); })
);
document.querySelector(".keys").addEventListener("click", (e) => {
  const k = e.target.closest(".key");
  if (!k) return;
  if (k.dataset.d) typeDigit(k.dataset.d);
  else if (k.dataset.act === "clear") clearAll();
  else if (k.dataset.act === "back") backspace();
  else if (k.dataset.act === "prev") move(-1);
  else if (k.dataset.act === "next") move(1);
  else if (k.dataset.act === "calc") printReceipt();
});

document.addEventListener("keydown", (e) => {
  if (e.ctrlKey || e.metaKey || e.altKey) return;
  const press = (sel) => {
    const el = document.querySelector(sel);
    if (!el) return;
    el.classList.add("pressed");
    setTimeout(() => el.classList.remove("pressed"), 100);
  };
  if (/^[0-9]$/.test(e.key)) { typeDigit(e.key); press(`.key[data-d="${e.key}"]`); }
  else if (e.key === "Backspace") { backspace(); press('[data-act="back"]'); }
  else if (e.key === "Escape") { clearAll(); press('[data-act="clear"]'); }
  else if (e.key === "ArrowUp") { e.preventDefault(); move(-1); press('[data-act="prev"]'); }
  else if (e.key === "ArrowDown") { e.preventDefault(); move(1); press('[data-act="next"]'); }
  else if (e.key === "Enter" && !(e.target instanceof HTMLButtonElement)) { printReceipt(); press('[data-act="calc"]'); }
});

render();
