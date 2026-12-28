/* =====================================================
   공학용 계산기 — 수식 계산 엔진 (eval 미사용)
   토크나이저 → 재귀하강 파서 → 평가
   ===================================================== */

class CalcError extends Error {}

const FUNCS = ['asin', 'acos', 'atan', 'sin', 'cos', 'tan', 'log', 'ln', 'abs'];

function tokenize(src) {
  const tokens = [];
  let i = 0;
  while (i < src.length) {
    const ch = src[i];
    if (/\s/.test(ch)) { i++; continue; }

    const num = /^(\d+\.?\d*|\.\d+)(e[+-]\d+)?/.exec(src.slice(i));
    if (num) { tokens.push({ t: 'num', v: parseFloat(num[0]) }); i += num[0].length; continue; }

    if (ch === 'π') { tokens.push({ t: 'const', v: Math.PI }); i++; continue; }
    if (ch === 'e') { tokens.push({ t: 'const', v: Math.E }); i++; continue; }
    if (ch === '√') { tokens.push({ t: 'fn', v: 'sqrt' }); i++; continue; }

    const fn = FUNCS.find(f => src.startsWith(f, i));
    if (fn) { tokens.push({ t: 'fn', v: fn }); i += fn.length; continue; }

    if ('+-−×*÷/^!%'.includes(ch)) {
      const map = { '-': '−', '*': '×', '/': '÷' };
      tokens.push({ t: 'op', v: map[ch] || ch });
      i++;
      continue;
    }
    if (ch === '(') { tokens.push({ t: '(' }); i++; continue; }
    if (ch === ')') { tokens.push({ t: ')' }); i++; continue; }

    throw new CalcError(`알 수 없는 문자: ${ch}`);
  }
  return tokens;
}

function factorial(n) {
  if (!Number.isInteger(n) || n < 0) throw new CalcError('팩토리얼은 0 이상의 정수만 가능');
  if (n > 170) throw new CalcError('값이 너무 큽니다');
  let r = 1;
  for (let k = 2; k <= n; k++) r *= k;
  return r;
}

// 삼각함수 결과의 부동소수점 잡음(예: sin(180°) = 1.2e-16)을 0으로 정리
const snap = x => (Math.abs(x) < 1e-12 ? 0 : x);

function applyFn(name, x, degMode) {
  const toRad = v => (degMode ? (v * Math.PI) / 180 : v);
  const fromRad = v => (degMode ? (v * 180) / Math.PI : v);
  switch (name) {
    case 'sin': return snap(Math.sin(toRad(x)));
    case 'cos': return snap(Math.cos(toRad(x)));
    case 'tan': {
      if (Math.abs(Math.cos(toRad(x))) < 1e-12) throw new CalcError('tan 값이 정의되지 않음');
      return snap(Math.tan(toRad(x)));
    }
    case 'asin':
      if (x < -1 || x > 1) throw new CalcError('sin⁻¹은 -1~1 범위만 가능');
      return fromRad(Math.asin(x));
    case 'acos':
      if (x < -1 || x > 1) throw new CalcError('cos⁻¹은 -1~1 범위만 가능');
      return fromRad(Math.acos(x));
    case 'atan': return fromRad(Math.atan(x));
    case 'log':
      if (x <= 0) throw new CalcError('log는 0보다 큰 수만 가능');
      return Math.log10(x);
    case 'ln':
      if (x <= 0) throw new CalcError('ln은 0보다 큰 수만 가능');
      return Math.log(x);
    case 'sqrt':
      if (x < 0) throw new CalcError('음수의 제곱근은 계산할 수 없음');
      return Math.sqrt(x);
    case 'abs': return Math.abs(x);
  }
  throw new CalcError('알 수 없는 함수');
}

/*
  문법
  expr    = term (('+'|'−') term)*
  term    = unary (('×'|'÷') unary | 암묵적 곱 unary)*
  unary   = ('+'|'−') unary | power
  power   = postfix ('^' unary)?          (오른쪽 결합)
  postfix = primary ('!' | '%')*
  primary = 숫자 | π | e | '(' expr ')' | 함수 '(' expr ')'
*/
function parseAndEval(tokens, degMode) {
  let pos = 0;
  const peek = () => tokens[pos];
  const isOp = v => peek() && peek().t === 'op' && peek().v === v;
  const startsPrimary = tk => tk && (tk.t === 'num' || tk.t === 'const' || tk.t === 'fn' || tk.t === '(');

  function expr() {
    let v = term();
    while (isOp('+') || isOp('−')) {
      const op = tokens[pos++].v;
      const r = term();
      v = op === '+' ? v + r : v - r;
    }
    return v;
  }

  function term() {
    let v = unary();
    for (;;) {
      if (isOp('×') || isOp('÷')) {
        const op = tokens[pos++].v;
        const r = unary();
        if (op === '÷') {
          if (r === 0) throw new CalcError('0으로 나눌 수 없음');
          v /= r;
        } else {
          v *= r;
        }
      } else if (startsPrimary(peek())) {
        v *= unary(); // 2π, 3(4+5), 2sin(30) 같은 암묵적 곱
      } else {
        return v;
      }
    }
  }

  function unary() {
    if (isOp('−')) { pos++; return -unary(); }
    if (isOp('+')) { pos++; return unary(); }
    return power();
  }

  function power() {
    const base = postfix();
    if (isOp('^')) {
      pos++;
      const exp = unary();
      if (base === 0 && exp < 0) throw new CalcError('0의 음수 거듭제곱은 계산할 수 없음');
      const r = Math.pow(base, exp);
      if (Number.isNaN(r)) throw new CalcError('실수 범위에서 계산할 수 없음');
      return r;
    }
    return base;
  }

  function postfix() {
    let v = primary();
    while (isOp('!') || isOp('%')) {
      const op = tokens[pos++].v;
      v = op === '!' ? factorial(v) : v / 100;
    }
    return v;
  }

  function primary() {
    const tk = peek();
    if (!tk) throw new CalcError('수식이 완성되지 않음');
    if (tk.t === 'num' || tk.t === 'const') { pos++; return tk.v; }
    if (tk.t === '(') {
      pos++;
      const v = expr();
      if (!peek() || peek().t !== ')') throw new CalcError('괄호가 닫히지 않음');
      pos++;
      return v;
    }
    if (tk.t === 'fn') {
      pos++;
      if (!peek() || peek().t !== '(') throw new CalcError(`${tk.v === 'sqrt' ? '√' : tk.v} 뒤에는 ( 가 필요함`);
      pos++;
      const v = expr();
      if (!peek() || peek().t !== ')') throw new CalcError('괄호가 닫히지 않음');
      pos++;
      return applyFn(tk.v, v, degMode);
    }
    if (tk.t === ')') throw new CalcError('괄호 짝이 맞지 않음');
    throw new CalcError('수식이 올바르지 않음');
  }

  const value = expr();
  if (pos < tokens.length) {
    throw new CalcError(tokens[pos].t === ')' ? '괄호 짝이 맞지 않음' : '수식이 올바르지 않음');
  }
  return value;
}

// 결과 보정: 유효숫자 12자리로 반올림해 0.1+0.2=0.3 처럼 표시
function formatNumber(n) {
  if (!Number.isFinite(n)) throw new CalcError('계산 범위를 벗어남');
  const rounded = Number(n.toPrecision(12));
  const str = (Object.is(rounded, -0) ? 0 : rounded).toString();
  return str.startsWith('-') ? '−' + str.slice(1) : str;
}

function evaluate(src, degMode = true) {
  const tokens = tokenize(src);
  if (tokens.length === 0) throw new CalcError('수식이 비어 있음');
  return formatNumber(parseAndEval(tokens, degMode));
}

if (typeof module !== 'undefined' && module.exports) {
  module.exports = { evaluate, CalcError };
}

/* =====================================================
   UI
   ===================================================== */
if (typeof document !== 'undefined') {
  const HISTORY_KEY = 'sci-calc-history';
  const THEME_KEY = 'sci-calc-theme';
  const MAX_HISTORY = 50;

  const $ = id => document.getElementById(id);
  const exprEl = $('expr');
  const resultEl = $('result');
  const msgEl = $('msg');
  const modeBadge = $('modeBadge');
  const errBadge = $('errBadge');
  const historyList = $('historyList');
  const historyEmpty = $('historyEmpty');
  const historyPanel = $('history');

  const state = {
    expr: '',
    lastResult: '',
    justEvaluated: false, // = 직후
    error: false,
    degMode: true,
    history: [],
  };

  const FUNC_END = /(asin|acos|atan|sin|cos|tan|log|ln|abs|√)\($/;
  const BINARY = ['+', '−', '×', '÷', '^'];
  const isDigitOrDot = s => /^[\d.]$/.test(s);

  /* ---------- 화면 갱신 ---------- */
  function render() {
    exprEl.textContent = state.expr || '0';
    exprEl.scrollLeft = exprEl.scrollWidth;
    modeBadge.textContent = state.degMode ? 'DEG' : 'RAD';
    errBadge.hidden = !state.error;
    $('modeKey').innerHTML = state.degMode
      ? '<span class="on">DEG</span><br>RAD'
      : 'DEG<br><span class="on">RAD</span>';

    if (!state.error && !state.justEvaluated) {
      // 입력 중 미리보기: 계산 가능할 때만 보여준다
      resultEl.classList.remove('error');
      msgEl.innerHTML = '&nbsp;';
      try {
        const hasOperation = /[+−×÷^!%()]|[a-zπe√]/.test(state.expr);
        resultEl.textContent = state.expr && hasOperation ? evaluate(state.expr, state.degMode) : '\u00a0';
      } catch {
        resultEl.textContent = '\u00a0';
      }
    }
  }

  function showError(message) {
    state.error = true;
    state.justEvaluated = false;
    resultEl.textContent = 'Error';
    resultEl.classList.add('error');
    msgEl.textContent = message;
    render();
  }

  function clearError() {
    state.error = false;
    state.expr = '';
    state.justEvaluated = false;
    resultEl.classList.remove('error');
    msgEl.innerHTML = '&nbsp;';
  }

  /* ---------- 입력 ---------- */
  function insert(text) {
    if (state.error) clearError();

    if (state.justEvaluated) {
      state.justEvaluated = false;
      resultEl.classList.remove('error');
      if (BINARY.includes(text) || text === '!' || text === '%') {
        state.expr = state.lastResult; // 결과에 이어서 계산
      } else if (text === '^2' || text === '^(-1)') {
        state.expr = state.lastResult;
      } else {
        state.expr = '';
      }
    }

    // 연산자 연속 입력 시 마지막 연산자 교체
    if (BINARY.includes(text) && state.expr) {
      const last = state.expr.slice(-1);
      if (BINARY.includes(last) && !(text === '−' && last !== '−')) {
        state.expr = state.expr.slice(0, -1);
      }
    }
    // 수식 맨 앞 연산자: 마이너스만 허용 (나머지는 0 뒤에 붙임)
    if (!state.expr && BINARY.includes(text) && text !== '−') {
      state.expr = '0';
    }
    // 한 숫자에 소수점 두 번 방지
    if (text === '.') {
      const tail = /[\d.]*$/.exec(state.expr)[0];
      if (tail.includes('.')) return;
      if (tail === '') state.expr += '0';
    }
    // 앞자리 0 정리: "05" -> "5"
    if (/^\d$/.test(text) && /(^|[^\d.])0$/.test(state.expr)) {
      state.expr = state.expr.slice(0, -1);
    }

    state.expr += text;
    render();
  }

  function backspace() {
    if (state.error) { clearError(); render(); return; }
    if (state.justEvaluated) { state.justEvaluated = false; resultEl.classList.remove('error'); }
    state.expr = FUNC_END.test(state.expr) ? state.expr.replace(FUNC_END, '') : state.expr.slice(0, -1);
    render();
  }

  function allClear() {
    clearError();
    resultEl.textContent = '\u00a0';
    render();
  }

  function toggleSign() {
    if (state.error) clearError();
    if (state.justEvaluated) {
      state.justEvaluated = false;
      state.expr = state.lastResult;
    }
    if (!state.expr) return;
    if (/^−\(.*\)$/.test(state.expr)) state.expr = state.expr.slice(2, -1);
    else state.expr = `−(${state.expr})`;
    render();
  }

  function insertAns() {
    if (!state.lastResult) return;
    insert(state.lastResult);
  }

  function equals() {
    if (state.error) return;
    if (!state.expr) return;
    try {
      const expr = state.expr;
      const result = evaluate(expr, state.degMode);
      state.lastResult = result;
      state.justEvaluated = true;
      resultEl.classList.remove('error');
      resultEl.textContent = result;
      msgEl.innerHTML = '&nbsp;';
      addHistory(expr, result);
      render();
    } catch (e) {
      showError(e instanceof CalcError ? e.message : '계산할 수 없음');
    }
  }

  function toggleMode() {
    state.degMode = !state.degMode;
    render();
  }

  /* ---------- 기록 ---------- */
  function loadHistory() {
    try {
      const raw = JSON.parse(localStorage.getItem(HISTORY_KEY) || '[]');
      state.history = Array.isArray(raw) ? raw.slice(0, MAX_HISTORY) : [];
    } catch {
      state.history = [];
    }
  }

  function saveHistory() {
    try { localStorage.setItem(HISTORY_KEY, JSON.stringify(state.history)); } catch { /* 저장 불가 시 무시 */ }
  }

  function addHistory(expr, result) {
    state.history.unshift({ expr, result });
    state.history = state.history.slice(0, MAX_HISTORY);
    saveHistory();
    renderHistory();
  }

  function renderHistory() {
    historyList.textContent = '';
    state.history.forEach((item, idx) => {
      const li = document.createElement('li');
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.dataset.idx = idx;
      const e = document.createElement('span');
      e.className = 'h-expr';
      e.textContent = item.expr + ' =';
      const r = document.createElement('span');
      r.className = 'h-res';
      r.textContent = item.result;
      btn.append(e, r);
      li.append(btn);
      historyList.append(li);
    });
    historyEmpty.hidden = state.history.length > 0;
  }

  historyList.addEventListener('click', ev => {
    const btn = ev.target.closest('button[data-idx]');
    if (!btn) return;
    const item = state.history[Number(btn.dataset.idx)];
    if (!item) return;
    clearError();
    state.expr = item.expr;
    state.lastResult = item.result;
    resultEl.textContent = '\u00a0';
    render();
  });

  $('historyClear').addEventListener('click', () => {
    state.history = [];
    saveHistory();
    renderHistory();
  });

  $('historyToggle').addEventListener('click', () => {
    const open = historyPanel.classList.toggle('open');
    $('historyToggle').setAttribute('aria-expanded', String(open));
  });

  /* ---------- 테마 ---------- */
  function applyTheme(theme) {
    document.documentElement.dataset.theme = theme;
  }
  const savedTheme = (() => { try { return localStorage.getItem(THEME_KEY); } catch { return null; } })();
  applyTheme(savedTheme || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'));

  $('themeToggle').addEventListener('click', () => {
    const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    applyTheme(next);
    try { localStorage.setItem(THEME_KEY, next); } catch { /* 무시 */ }
  });

  /* ---------- 키패드 / 키보드 ---------- */
  const ACTIONS = {
    equals, clear: allClear, back: backspace, sign: toggleSign, ans: insertAns, mode: toggleMode,
  };

  document.querySelector('.keys').addEventListener('click', ev => {
    const btn = ev.target.closest('button.key');
    if (!btn) return;
    if (btn.dataset.act) ACTIONS[btn.dataset.act]();
    else if (btn.dataset.ins != null) insert(btn.dataset.ins);
  });

  document.addEventListener('keydown', ev => {
    if (ev.ctrlKey || ev.metaKey || ev.altKey) return;
    const k = ev.key;
    const map = { '*': '×', '/': '÷', '-': '−', 'p': 'π', 'P': 'π' };

    if (k === 'Enter' || k === '=') { ev.preventDefault(); equals(); return; }
    if (k === 'Backspace') { ev.preventDefault(); backspace(); return; }
    if (k === 'Escape') { allClear(); return; }
    if (/^[0-9]$/.test(k) || k === '.') { insert(k); return; }
    if (['+', '-', '*', '/', '^', '(', ')', '!', '%', 'e', 'p', 'P'].includes(k)) {
      if (k === '/' ) ev.preventDefault(); // 브라우저 빠른 검색 방지
      insert(map[k] || k);
    }
  });

  loadHistory();
  renderHistory();
  render();
}
