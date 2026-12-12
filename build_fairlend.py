from pathlib import Path

# ============================================================
# FAIRLEND AI
# Shared design system
# ============================================================

CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;450;500;550;600;650;700&family=Manrope:wght@500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

:root {
  color-scheme: light;

  --bg: #F7F7F4;
  --surface: #FFFFFF;
  --raised: #FFFFFF;
  --muted: #F0F2F5;
  --ink: #152238;
  --secondary: #526078;
  --quiet: #667085;
  --line: #E0E5EB;
  --strong-line: #CBD3DF;
  --accent: #315CEB;
  --accent-hover: #2149C9;
  --accent-soft: #EAF0FF;
  --on-accent: #FFFFFF;

  --success: #116A50;
  --success-bg: #E3F5ED;
  --warning: #875000;
  --warning-bg: #FFF1D8;
  --error: #AE3140;
  --error-bg: #FDECEF;
  --info: #254FBC;
  --info-bg: #EAF0FF;
  --neutral: #526078;
  --neutral-bg: #EDF0F5;
  --fairness: #7044A8;
  --fairness-bg: #F1EAFC;

  --low: var(--success);
  --elevated: var(--warning);
  --review: var(--warning);
  --verified: var(--success);
  --unverified: var(--neutral);
  --pending: var(--info);

  --chart-a: #315CEB;
  --chart-c: #138674;
  --chart-track: #E9EDF3;
  --chart-grid: #DEE4ED;
  --disabled: #69758A;
  --disabled-bg: #E8EBF0;
  --focus: #315CEB;
  --overlay: rgba(10, 22, 44, .42);

  --shadow-1: 0 2px 5px rgba(20, 34, 56, .035);
  --shadow-2: 0 12px 32px rgba(20, 34, 56, .10);
  --shadow-3: 0 28px 80px rgba(10, 24, 48, .20);

  --display: 'Manrope', Arial, sans-serif;
  --body: 'Inter', Arial, sans-serif;
  --mono: 'JetBrains Mono', Consolas, monospace;

  --fs-display: clamp(40px, 5.5vw, 78px);
  --fs-h1: clamp(27px, 3vw, 38px);
  --fs-h2: 23px;
  --fs-h3: 18px;
  --fs-h4: 15px;
  --fs-large: 17px;
  --fs-body: 14px;
  --fs-small: 13px;
  --fs-caption: 12px;
  --fs-eyebrow: 11px;

  --s1: 4px;
  --s2: 8px;
  --s3: 12px;
  --s4: 16px;
  --s5: 20px;
  --s6: 24px;
  --s8: 32px;
  --s10: 40px;
  --s12: 48px;
  --s16: 64px;
  --s20: 80px;

  --r1: 4px;
  --r2: 7px;
  --r3: 12px;
  --r4: 16px;
  --pill: 999px;

  --container: 1500px;
  --reading: 760px;
  --sidebar: 246px;
  --rail: 76px;
  --header: 64px;
  --columns: 12;
  --gutter: 24px;

  --fast: 150ms;
  --normal: 230ms;
  --slow: 350ms;
  --chart-time: 600ms;
  --ease: cubic-bezier(.22,.61,.36,1);
  --ring: 0 0 0 3px var(--accent-soft);

  --z-top: 20;
  --z-overlay: 30;
  --z-nav: 40;
  --z-toast: 60;
}

[data-theme="dark"] {
  color-scheme: dark;

  --bg: #101722;
  --surface: #192536;
  --raised: #202E40;
  --muted: #202E40;
  --ink: #F4F5F7;
  --secondary: #BCC7D8;
  --quiet: #A8B2C2;
  --line: #2D3B4E;
  --strong-line: #44546A;
  --accent: #91AAFF;
  --accent-hover: #AEC0FF;
  --accent-soft: #25395D;
  --on-accent: #101722;

  --success: #78DCB1;
  --success-bg: #163D35;
  --warning: #F4C47D;
  --warning-bg: #45341F;
  --error: #FF9EA8;
  --error-bg: #492832;
  --info: #A9BEFF;
  --info-bg: #25395D;
  --neutral: #C0CBDD;
  --neutral-bg: #2B394C;
  --fairness: #CBAAFF;
  --fairness-bg: #382B50;

  --chart-a: #839FFF;
  --chart-c: #55C9B2;
  --chart-track: #2B394C;
  --chart-grid: #34445A;
  --disabled: #96A6BA;
  --disabled-bg: #263548;
  --focus: #A6B9FF;
  --overlay: rgba(0, 6, 18, .66);

  --shadow-1: 0 2px 6px rgba(0,0,0,.12);
  --shadow-2: 0 14px 36px rgba(0,0,0,.22);
  --shadow-3: 0 32px 90px rgba(0,0,0,.38);
}

* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font: var(--fs-body)/1.6 var(--body);
  -webkit-font-smoothing: antialiased;
  transition: background var(--normal), color var(--normal);
}
button, input, select, textarea { font: inherit; }
button, a, input, select, textarea, summary {
  -webkit-tap-highlight-color: transparent;
}
button, a { touch-action: manipulation; }
button { cursor: pointer; }
button:disabled {
  background: var(--disabled-bg);
  color: var(--disabled);
  border-color: var(--line);
  cursor: not-allowed;
  transform: none;
}
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
:focus-visible {
  outline: 2px solid var(--focus);
  outline-offset: 3px;
}
::selection { background: var(--accent-soft); color: var(--ink); }

h1,h2,h3,h4 {
  font-family: var(--display);
  letter-spacing: -.035em;
  line-height: 1.25;
  margin: 0;
}
h1 { font-size: var(--fs-h1); font-weight: 800; }
h2 { font-size: var(--fs-h2); font-weight: 750; }
h3 { font-size: var(--fs-h3); font-weight: 750; }
h4 { font-size: var(--fs-h4); font-weight: 700; }
p { margin: 0 0 var(--s3); }
small,.caption { font-size: var(--fs-caption); color: var(--secondary); }
.muted { color: var(--secondary); }
.quiet { color: var(--quiet); }
.accent { color: var(--accent); }
.large { font-size: var(--fs-large); }
.small { font-size: var(--fs-small); }
.mono, .num, code, time {
  font-family: var(--mono);
  font-variant-numeric: tabular-nums;
}
.num { white-space: nowrap; }
code { font-size: .91em; overflow-wrap: anywhere; }
pre {
  white-space: pre-wrap;
  overflow-wrap: anywhere;
  padding: var(--s5);
  color: var(--ink);
  background: var(--muted);
  border-radius: var(--r2);
  font: 12px/1.75 var(--mono);
}
.eyebrow {
  font: 600 var(--fs-eyebrow)/1.5 var(--body);
  text-transform: uppercase;
  letter-spacing: .12em;
  color: var(--secondary);
}
.display {
  font: 800 var(--fs-display)/1.07 var(--display);
  letter-spacing: -.055em;
  max-width: 900px;
  margin: var(--s5) 0;
}
hr { border: 0; border-top: 1px solid var(--line); margin: var(--s6) 0; }
[hidden] { display: none !important; }
.skip {
  position: fixed; top: -100px; left: 16px;
  background: var(--surface); padding: 12px; z-index: 100;
}
.skip:focus { top: 12px; }

.row,.spread,.actions,.legend,.brand,.navlink,.topbar,.badge {
  display: flex;
  align-items: center;
  gap: var(--s3);
}
.row,.spread,.actions,.legend { flex-wrap: wrap; }
.spread { justify-content: space-between; }
.actions { gap: var(--s2); }
.stack { display: grid; gap: var(--s5); min-width: 0; }
.grid2,.grid3,.grid4,.split {
  display: grid;
  gap: var(--gutter);
  min-width: 0;
}
.grid2 { grid-template-columns: repeat(2,minmax(0,1fr)); }
.grid3 { grid-template-columns: repeat(3,minmax(0,1fr)); }
.grid4 { grid-template-columns: repeat(4,minmax(0,1fr)); }
.split { grid-template-columns: minmax(0,1.5fr) minmax(0,1fr); }
.grid2 > *, .grid3 > *, .grid4 > *, .split > * { min-width: 0; }
.grow { flex: 1; min-width: 0; }
.mt { margin-top: var(--s5); }
.mb { margin-bottom: var(--s5); }
.reading { max-width: var(--reading); }
.right { text-align: right; }
.wrap { overflow-wrap: anywhere; white-space: pre-wrap; }
.icon {
  width: 19px; height: 19px;
  flex: 0 0 auto;
  stroke: currentColor;
  stroke-width: 1.7;
  stroke-linecap: round;
  stroke-linejoin: round;
  fill: none;
}

.btn, .iconbtn, .seg button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--s2);
  min-height: 40px;
  border: 1px solid transparent;
  padding: 0 var(--s4);
  border-radius: var(--r2);
  font-size: 13px;
  font-weight: 600;
  white-space: nowrap;
  color: var(--ink);
  background: transparent;
  transition: background var(--fast), border-color var(--fast),
              transform var(--fast) var(--ease), color var(--fast);
}
.btn:hover,.iconbtn:hover { background: var(--muted); text-decoration: none; }
.btn:active:not(:disabled),.iconbtn:active { transform: scale(.97); }
.btn.primary { background: var(--accent); color: var(--on-accent); }
.btn.primary:hover { background: var(--accent-hover); }
.btn.secondary,.iconbtn { background: var(--surface); border-color: var(--line); }
.btn.secondary:hover,.iconbtn:hover { border-color: var(--strong-line); background: var(--muted); }
.btn.tertiary { color: var(--accent); }
.btn.danger { color: var(--error); border-color: var(--line); }
.btn.compact { min-height: 32px; padding: 0 10px; font-size: 12px; }
.iconbtn { padding: 0; width: 40px; flex-shrink: 0; }
.btn:disabled { background: var(--disabled-bg); color: var(--disabled); }
.seg {
  display: inline-flex;
  flex-wrap: wrap;
  gap: 3px;
  padding: 4px;
  background: var(--muted);
  border-radius: var(--r2);
}
.seg button { min-height: 32px; padding: 0 13px; color: var(--secondary); }
.seg button[aria-pressed=true] {
  background: var(--surface); color: var(--ink); box-shadow: var(--shadow-1);
}
.badge {
  display: inline-flex;
  width: fit-content;
  gap: 6px;
  padding: 4px 9px;
  border-radius: var(--pill);
  font: 550 12px/1.5 var(--body);
  background: var(--neutral-bg);
  color: var(--neutral);
}
.badge::before {
  content: ""; width: 6px; height: 6px;
  border-radius: 50%; background: currentColor; flex-shrink: 0;
}
.success { color: var(--success); background: var(--success-bg); }
.warning { color: var(--warning); background: var(--warning-bg); }
.error { color: var(--error); background: var(--error-bg); }
.info { color: var(--info); background: var(--info-bg); }
.fairness { color: var(--fairness); background: var(--fairness-bg); }
.notice {
  border-left: 3px solid currentColor;
  padding: var(--s4) var(--s5);
  border-radius: 0 var(--r2) var(--r2) 0;
  line-height: 1.65;
  font-size: var(--fs-small);
}
.notice strong { font-weight: 650; }
.notice p:last-child { margin-bottom: 0; }

label.field { display: grid; gap: 6px; min-width: 0; }
.field > span, legend {
  color: var(--secondary);
  font-weight: 550;
  font-size: var(--fs-small);
}
input:not([type=checkbox]):not([type=radio]):not([type=range]),
select,textarea {
  width: 100%;
  min-width: 0;
  min-height: 42px;
  background: var(--surface);
  color: var(--ink);
  border: 1px solid var(--strong-line);
  border-radius: var(--r2);
  padding: 9px 12px;
  transition: border-color var(--fast), box-shadow var(--fast);
}
input:focus,select:focus,textarea:focus {
  border-color: var(--focus) !important;
  box-shadow: var(--ring);
}
input[type=checkbox],input[type=radio],input[type=range] {
  accent-color: var(--accent);
}
input[type=checkbox],input[type=radio] { width: 17px; height: 17px; }
input[type=range] { width: 100%; }
textarea { resize: vertical; min-height: 105px; }
fieldset { border: 0; margin: 0; padding: 0; min-width: 0; }
.check { display: inline-flex; align-items: center; gap: 8px; }
.filters {
  display: flex; gap: var(--s3);
  align-items: end; flex-wrap: wrap;
}
.filters > label { flex: 1 1 140px; }
.filters > .search { flex: 2 1 220px; }

.brand {
  font: 800 18px var(--display);
  letter-spacing: -.055em;
  white-space: nowrap;
}
.brand b { font-weight: 800; }
.brand em { color: var(--accent); font-style: normal; }
.mark { width: 32px; height: 32px; flex: 0 0 auto; }
.sidebar {
  position: fixed; inset: 0 auto 0 0;
  background: var(--surface);
  border-right: 1px solid var(--line);
  width: var(--sidebar);
  z-index: var(--z-nav);
  display: flex;
  flex-direction: column;
  padding: 0 14px 16px;
  transition: width var(--normal) var(--ease),
              transform var(--normal) var(--ease);
}
.sidebar .brand { min-height: 76px; padding: 0 10px; }
.sidebar nav { overflow-y: auto; flex: 1; padding: 4px 0; }
.navgroup { padding: 21px 12px 8px; font-size: 10px; }
.navlink {
  position: relative;
  min-height: 43px;
  padding: 10px 12px;
  border: 0;
  border-radius: var(--r2);
  color: var(--secondary);
  background: transparent;
  width: 100%;
  text-align: left;
  font-size: 13px;
  font-weight: 500;
  margin: 3px 0;
  transition: background var(--fast), color var(--fast);
}
.navlink:hover { background: var(--muted); color: var(--ink); }
.navlink.active {
  background: var(--accent-soft);
  color: var(--accent);
  font-weight: 650;
}
.navlink.active::before {
  content: "";
  position: absolute;
  left: 0; top: 10px; bottom: 10px;
  width: 3px;
  border-radius: var(--pill);
  background: var(--accent);
  animation: indicator var(--normal) var(--ease);
}
.sidefoot { padding: var(--s4) 10px 0; border-top: 1px solid var(--line); }
.workspace {
  margin-left: var(--sidebar);
  transition: margin var(--normal) var(--ease);
  min-width: 0;
}
.topbar {
  height: var(--header);
  padding: 0 clamp(16px,3vw,44px);
  position: sticky; top: 0;
  z-index: var(--z-top);
  background: var(--surface);
  border-bottom: 1px solid var(--line);
  justify-content: space-between;
}
.crumb {
  display: flex; align-items: center; gap: 10px;
  font-size: 13px; min-width: 0;
}
.crumb strong { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
#main {
  max-width: var(--container);
  margin: auto;
  padding: clamp(22px,3.2vw,48px);
  min-width: 0;
}
.page { display: grid; gap: var(--s6); min-width: 0; }
.page > * { min-width: 0; }
.pagehead { display: flex; justify-content: space-between; gap: 18px; align-items: end; flex-wrap: wrap; }
.pagehead h1 { margin: 5px 0 8px; }
.pagehead p { margin: 0; max-width: 740px; }
.mobile { display: none; }
.scrim { display: none; }

@media(min-width:981px) {
  body.collapsed .sidebar { width: var(--rail); }
  body.collapsed .workspace { margin-left: var(--rail); }
  body.collapsed .navtext,
  body.collapsed .navgroup,
  body.collapsed .sidefoot,
  body.collapsed .sidebar .brand b { display: none; }
  body.collapsed .navlink { justify-content: center; }
  body.collapsed .sidebar .brand { justify-content: center; padding: 0; }
}

.panel {
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: var(--r3);
  box-shadow: var(--shadow-1);
  padding: clamp(16px,2.1vw,30px);
  min-width: 0;
}
.panel > .spread:first-child { margin-bottom: var(--s5); }
.sectionhead { margin-bottom: var(--s4); }
.sectionhead p { margin: 5px 0 0; }
.kpis {
  display: grid;
  grid-template-columns: repeat(4,minmax(0,1fr));
  padding: var(--s6) 0;
  border-top: 1px solid var(--strong-line);
  border-bottom: 1px solid var(--strong-line);
}
.kpi { padding: 0 var(--s6); min-width: 0; }
.kpi:first-child { padding-left: 0; }
.kpi + .kpi { border-left: 1px solid var(--line); }
.kpi .value {
  font: 600 clamp(22px,2.3vw,35px)/1.3 var(--mono);
  letter-spacing: -.065em;
  margin: 9px 0 5px;
  font-variant-numeric: tabular-nums;
}
.kpi .value.smallvalue { font-size: 22px; }
.kpi .caption { display: block; }
.metric-title { font-size: 13px; color: var(--secondary); font-weight: 550; }
.tablewrap { overflow-x: auto; max-width: 100%; }
table {
  border-collapse: collapse;
  width: 100%;
  font-size: 13px;
  text-align: left;
}
th {
  padding: 12px 13px;
  color: var(--secondary);
  font-weight: 550;
  font-size: 12px;
  background: var(--muted);
  white-space: nowrap;
}
td { padding: 15px 13px; border-bottom: 1px solid var(--line); }
tr:last-child td { border-bottom: 0; }
tbody tr { transition: background var(--fast); }
tbody tr:hover { background: var(--muted); }
th .sort {
  padding: 0; background: none; border: 0;
  color: inherit; font-weight: inherit;
}
td .badge { white-space: nowrap; }
.pagination {
  display: flex; align-items: center; justify-content: space-between;
  flex-wrap: wrap; gap: 14px;
  padding-top: 18px;
  margin-top: 12px;
  border-top: 1px solid var(--line);
}
.definition {
  display: grid;
  grid-template-columns: minmax(110px,1fr) minmax(0,1.3fr);
  margin: 0;
}
.definition dt,.definition dd {
  margin: 0;
  padding: 13px 0;
  border-bottom: 1px solid var(--line);
  overflow-wrap: anywhere;
}
.definition dt { color: var(--secondary); padding-right: 14px; }
.definition dd { font-weight: 500; }
.definition > :nth-last-child(-n+2) { border-bottom: 0; }
.legend { gap: 18px; font-size: 12px; color: var(--secondary); }
.legend i {
  display: inline-block; width: 10px; height: 10px;
  border-radius: 3px; margin-right: 7px;
}
.chart { display: grid; gap: 21px; }
.chartgroup { display: grid; gap: 8px; }
.chartname { font-weight: 550; font-size: 13px; }
.barline {
  display: grid;
  grid-template-columns: 16px minmax(0,1fr) 82px;
  align-items: center; gap: 9px;
  font-size: 12px;
}
.track {
  background: var(--chart-track);
  height: 11px;
  border-radius: 3px;
  overflow: hidden;
}
.bar {
  height: 100%;
  width: var(--amount);
  background: var(--bar-color);
  border-radius: 3px;
  transform-origin: left;
  animation: grow var(--chart-time) var(--ease) both;
  transition: width var(--slow) var(--ease);
}
.barline:hover .bar { filter: brightness(1.09); }
.chartaxis { display: flex; justify-content: space-between; padding: 0 91px 0 25px; font-size: 11px; color: var(--secondary); }
.distribution {
  display: flex;
  height: 22px;
  border-radius: var(--r1);
  overflow: hidden;
  margin: 19px 0;
  background: var(--chart-track);
}
.distribution span { animation: grow var(--chart-time) var(--ease); transform-origin: left; }
.empty {
  text-align: center;
  padding: 32px 18px;
  background: var(--muted);
  border-radius: var(--r2);
  color: var(--secondary);
}
.empty h4 { color: var(--ink); margin-bottom: 7px; }
.empty p { margin: 0 auto; max-width: 480px; font-size: 13px; }
.empty .icon { width: 26px; height: 26px; margin-bottom: 8px; }
.timeline { display: grid; padding-left: 6px; }
.event {
  padding: 0 0 23px 22px;
  position: relative;
  border-left: 1px solid var(--strong-line);
  overflow-wrap: anywhere;
}
.event:last-child { padding-bottom: 0; border-color: transparent; }
.event::before {
  content: ""; position: absolute; top: 6px; left: -5px;
  width: 9px; height: 9px; border-radius: 50%;
  background: var(--accent);
  box-shadow: 0 0 0 4px var(--accent-soft);
}
.event time { display: block; font-size: 11px; color: var(--secondary); }
.event p { margin: 4px 0; }
details {
  padding: 14px 0; border-bottom: 1px solid var(--line);
}
summary {
  cursor: pointer;
  font-weight: 600;
  color: var(--ink);
}
details[open] summary { margin-bottom: 12px; }
details[open] > :not(summary) { animation: enter var(--normal) var(--ease); }
.tip {
  border-radius: 50%;
  width: 19px; height: 19px;
  padding: 0;
  border: 1px solid var(--strong-line);
  background: transparent;
  color: var(--secondary);
  font-size: 12px;
  cursor: help;
}
#tooltip {
  position: fixed;
  max-width: 260px;
  padding: 10px 13px;
  background: var(--ink);
  color: var(--surface);
  font-size: 12px;
  border-radius: var(--r2);
  pointer-events: none;
  z-index: 100;
  box-shadow: var(--shadow-2);
  animation: enter var(--fast) var(--ease);
}

dialog {
  width: min(590px,calc(100% - 28px));
  max-height: 90dvh;
  overflow: auto;
  color: var(--ink);
  margin: auto;
  padding: clamp(20px,3vw,32px);
  background: var(--raised);
  border: 1px solid var(--line);
  border-radius: var(--r3);
  box-shadow: var(--shadow-3);
}
dialog[open] { animation: zoom var(--normal) var(--ease); }
dialog::backdrop { background: var(--overlay); }
dialog .heading { margin-bottom: var(--s5); }
dialog form { display: grid; gap: var(--s4); }
.toast {
  position: fixed; bottom: 24px; right: 24px;
  max-width: min(400px,calc(100vw - 40px));
  z-index: var(--z-toast);
  background: var(--ink); color: var(--surface);
  padding: 14px 20px;
  border-radius: var(--r2);
  box-shadow: var(--shadow-2);
  animation: enter var(--normal) var(--ease);
}
.skeleton {
  background: var(--chart-track);
  height: 16px;
  border-radius: var(--r1);
  animation: loading 1s var(--ease) 2 alternate;
}
.hero {
  padding: clamp(32px,6vw,85px) 0;
  border-bottom: 1px solid var(--strong-line);
}
.swatches { display: grid; grid-template-columns: repeat(auto-fit,minmax(130px,1fr)); gap: 14px; }
.swatch { min-width: 0; }
.swatch div { height: 80px; border: 1px solid var(--line); border-radius: var(--r2); margin-bottom: 7px; }
.swatch code { font-size: 11px; }
.guide { max-width: 1180px; margin: auto; padding: 0 clamp(18px,5vw,60px) 70px; }
.guide section { padding: 44px 0; border-bottom: 1px solid var(--line); }
.guide section > h2 { margin-bottom: 22px; }
.guide .topbar { padding: 0; background: var(--bg); }
.guide .guide-nav { padding: 15px 0; gap: 18px; font-size: 13px; }
.guide .type-row { display: grid; grid-template-columns: 140px 1fr; align-items: baseline; gap: 15px; margin: 18px 0; }
footer { margin-top: 36px; color: var(--quiet); font-size: 12px; }

.enter { animation: enter var(--normal) var(--ease) both; }
.reveal { animation: reveal var(--slow) var(--ease) both; }
.kpi:nth-child(2) .value { animation-delay: 45ms; }
.kpi:nth-child(3) .value { animation-delay: 90ms; }
.kpi:nth-child(4) .value { animation-delay: 135ms; }

@keyframes enter {
  from { opacity: 0; transform: translateY(7px); }
  to { opacity: 1; transform: translateY(0); }
}
@keyframes reveal {
  from { opacity: 0; transform: translateX(-7px); }
  to { opacity: 1; transform: translateX(0); }
}
@keyframes grow {
  from { transform: scaleX(0); }
  to { transform: scaleX(1); }
}
@keyframes zoom {
  from { opacity: 0; transform: scale(.975) translateY(8px); }
  to { opacity: 1; transform: scale(1) translateY(0); }
}
@keyframes indicator {
  from { transform: scaleY(.2); opacity: 0; }
  to { transform: scaleY(1); opacity: 1; }
}
@keyframes loading { from { opacity: .5; } to { opacity: 1; } }

@media(max-width:1180px) {
  .split { grid-template-columns: 1fr; }
  .grid4 { grid-template-columns: repeat(2,minmax(0,1fr)); }
  .kpi { padding: 0 15px; }
}
@media(max-width:980px) {
  .workspace { margin-left: 0; }
  .sidebar { transform: translateX(-102%); width: min(285px,88vw); }
  body.drawer .sidebar { transform: translateX(0); }
  body.drawer .scrim {
    display: block; position: fixed; inset: 0;
    background: var(--overlay); z-index: var(--z-overlay);
    border: 0; width: 100%; height: 100%;
  }
  body.drawer { overflow: hidden; }
  .desktop { display: none !important; }
  .mobile { display: inline-flex; }
  .grid3 { grid-template-columns: repeat(2,minmax(0,1fr)); }
}
@media(max-width:680px) {
  :root { --gutter: 16px; --header: 58px; }
  .grid2,.grid3,.grid4,.split { grid-template-columns: 1fr; }
  .kpis { grid-template-columns: repeat(2,minmax(0,1fr)); row-gap: 24px; }
  .kpi:nth-child(odd) { border-left: 0; padding-left: 0; }
  .kpi .value { font-size: 24px; }
  .page { gap: 20px; }
  .topbar { padding: 0 15px; }
  #main { padding: 22px 16px; }
  .crumb .muted,.crumb .divider,.wide-only { display: none; }
  .topbar .actions { flex-wrap: nowrap; }
  .filters > label { flex: 1 1 130px; }
  .filters > .search { flex-basis: 100%; }
  .btn { padding: 0 12px; }
  .panel { padding: 17px; }
  .guide .type-row { grid-template-columns: 1fr; gap: 5px; }
  .definition { grid-template-columns: minmax(95px,.9fr) minmax(0,1.2fr); }
  th,td { padding: 12px 10px; }
  .toast { right: 16px; bottom: 16px; }
  .pagehead .actions { width: 100%; }
}
@media(prefers-reduced-motion:reduce) {
  *,*::before,*::after {
    animation-duration: .01ms !important;
    animation-delay: 0ms !important;
    transition-duration: .01ms !important;
    scroll-behavior: auto !important;
  }
}
@media print {
  .sidebar,.topbar,.actions,.btn,.iconbtn,.scrim,.toast { display: none !important; }
  .workspace { margin: 0; }
  .panel { box-shadow: none; break-inside: avoid; }
  body { background: var(--surface); }
}
"""

# ============================================================
# Reusable browser components and utility functions
# ============================================================

COMMON = r"""
const $ = id => document.getElementById(id);

const esc = value => String(value ?? '').replace(/[&<>"']/g,
  c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])
);

const number = value => value == null ? '—' :
  new Intl.NumberFormat('en-US',{maximumFractionDigits:2}).format(value);

const percent = value => value == null ? '—' : (value * 100).toFixed(2) + '%';

const signed = x => x == null ? '—' :
  (x > 0 ? '+' : '') + x.toFixed(2) + ' pp';

const storage = {
  read(key, fallback) {
    try { return JSON.parse(localStorage.getItem('fairlend.'+key)) ?? fallback; }
    catch { return fallback; }
  },
  write(key,value) {
    try {
      localStorage.setItem('fairlend.'+key,JSON.stringify(value));
      return true;
    } catch { return false; }
  }
};

const paths = {
  home:'M3 3h7v7H3z M14 3h7v7h-7z M3 14h7v7H3z M14 14h7v7h-7z',
  people:'M16 21v-2a4 4 0 0 0-4-4H7a4 4 0 0 0-4 4v2 M13 7a4 4 0 1 1-8 0 4 4 0 1 1 8 0 M17 4a4 4 0 0 1 0 7 M21 21v-2a4 4 0 0 0-3-4',
  file:'M5 3h10l4 4v14H5z M14 3v5h5 M8 12h8 M8 16h6',
  explain:'M4 19h16 M4 15h11 M4 11h16 M4 7h7 M4 3h13',
  scale:'M12 3v17 M5 6h14 M5 6l-4 8h8z M19 6l-4 8h8z M7 21h10',
  sliders:'M4 5h16 M4 12h16 M4 19h16 M8 3v4 M16 10v4 M10 17v4',
  review:'M4 4h16v13H9l-5 4z M8 8h8 M8 12h5',
  clock:'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0 M12 7v5l3 2',
  shield:'M12 3l8 3v6c0 5-4 8-8 10-4-2-8-5-8-10V6z M8 12l3 3 5-6',
  layers:'M12 3l10 5-10 5L2 8z M2 12l10 5 10-5 M2 16l10 5 10-5',
  menu:'M3 5h18 M3 12h18 M3 19h18',
  moon:'M20 15A9 9 0 0 1 9 4a9 9 0 1 0 11 11z',
  sun:'M16 12a4 4 0 1 1-8 0 4 4 0 1 1 8 0 M12 2v2 M12 20v2 M2 12h2 M20 12h2 M5 5l1 1 M18 18l1 1 M5 19l1-1 M18 6l1-1',
  close:'M5 5l14 14 M19 5L5 19',
  arrow:'M4 12h16 M14 6l6 6-6 6',
  download:'M12 3v12 M7 10l5 5 5-5 M4 16v5h16v-5',
  empty:'M4 5h16v14H4z M4 13h5l2 3h2l2-3h5',
  collapse:'M3 4h18v16H3z M9 4v16 M16 9l-3 3 3 3',
  plus:'M12 4v16 M4 12h16',
  upload:'M12 16V4 M7 9l5-5 5 5 M4 16v5h16v-5'
};

function icon(name) {
  return `<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">
    <path d="${paths[name] || paths.file}"/></svg>`;
}

function logo() {
  return `<div class="brand">
    <svg class="mark" viewBox="0 0 36 36" aria-hidden="true">
      <path fill="var(--accent)" d="M3 4H33L27 11H10V32H3Z"/>
      <path fill="var(--ink)" d="M14 15H29L23 22H14Z"/>
      <path fill="var(--accent)" d="M14 26H21V32H14Z"/>
    </svg>
    <b>FAIRLEND <em>AI</em></b>
  </div>`;
}

function button(text,action,kind='secondary',symbol='') {
  return `<button type="button" class="btn ${kind}" data-action="${esc(action)}">
    ${symbol ? icon(symbol) : ''}${esc(text)}</button>`;
}

function iconButton(name,action,label,extra='') {
  return `<button type="button" class="iconbtn ${extra}"
    data-action="${esc(action)}" aria-label="${esc(label)}"
    title="${esc(label)}">${icon(name)}</button>`;
}

function badge(text,tone='') {
  return `<span class="badge ${tone}">${esc(text)}</span>`;
}

function tip(text) {
  return `<button type="button" class="tip"
    aria-label="${esc(text)}" data-tip="${esc(text)}">?</button>`;
}

function notice(text,tone='info') {
  return `<div class="notice ${tone}">${text}</div>`;
}

function empty(title,text) {
  return `<div class="empty">${icon('empty')}
    <h4>${esc(title)}</h4><p>${esc(text)}</p></div>`;
}

function panel(title,content,action='') {
  return `<section class="panel">
    <div class="spread"><h3>${title}</h3>${action}</div>
    ${content}</section>`;
}

function field(label,name,value='',type='text',attrs='') {
  return `<label class="field">
    <span>${esc(label)}</span>
    <input type="${type}" name="${esc(name)}" value="${esc(value)}" ${attrs}>
  </label>`;
}

function selectField(label,name,options,value='',attrs='') {
  return `<label class="field">
    <span>${esc(label)}</span>
    <select name="${esc(name)}" ${attrs}>
      ${options.map(o => {
        const [key,text] = Array.isArray(o) ? o : [o,o];
        return `<option value="${esc(key)}"
          ${String(key)===String(value)?'selected':''}>${esc(text)}</option>`;
      }).join('')}
    </select></label>`;
}

function table(head,rows,label='Data table') {
  return `<div class="tablewrap" tabindex="0" role="region"
    aria-label="${esc(label)}">
    <table><thead><tr>${head.map(h=>`<th scope="col">${h}</th>`).join('')}
    </tr></thead><tbody>
      ${rows.map(row=>`<tr>${row.map(c=>`<td>${c}</td>`).join('')}</tr>`).join('')}
    </tbody></table></div>`;
}

function definitions(items) {
  return `<dl class="definition">
    ${items.map(([k,v])=>`<dt>${esc(k)}</dt><dd>${v}</dd>`).join('')}
  </dl>`;
}

function kpi(label,value,note) {
  return `<div class="kpi">
    <div class="metric-title">${label}</div>
    <div class="value reveal">${value}</div>
    <span class="caption">${note}</span></div>`;
}

function legend() {
  return `<div class="legend">
    <span><i style="background:var(--chart-a)"></i>Model A</span>
    <span><i style="background:var(--chart-c)"></i>Model C</span>
  </div>`;
}

function comparisonChart(rows,max=50,unit=' pp',digits=2) {
  return `<div class="chart" role="group" aria-label="Model comparison">
    ${legend()}
    ${rows.map(([name,a,c])=>`<div class="chartgroup">
      <div class="chartname">${esc(name)}</div>
      ${[a,c].map((v,i)=>{
        const model=i?'C':'A';
        const description=`${name}, Model ${model}: ${v.toFixed(digits)}${unit}`;
        return `<div class="barline" tabindex="0" data-tip="${esc(description)}"
          aria-label="${esc(description)}">
          <span class="mono">${model}</span>
          <div class="track"><div class="bar" style="
            --amount:${Math.min(100,Math.max(0,v/max*100))}%;
            --bar-color:var(--chart-${model.toLowerCase()})"></div></div>
          <span class="num right">${v.toFixed(digits)}${unit}</span>
        </div>`;
      }).join('')}
    </div>`).join('')}
    <div class="chartaxis"><span>0</span><span>${max/2}</span>
      <span>${max}${unit}</span></div>
  </div>`;
}

function segmented(options,current,action) {
  return `<div class="seg" role="group" aria-label="View selection">
    ${options.map(([key,label])=>`<button type="button"
      aria-pressed="${key===current}" data-action="${action}:${key}">
      ${esc(label)}</button>`).join('')}</div>`;
}

let toastTimer;
function notify(text) {
  const el=$('toast');
  el.textContent=text;
  el.hidden=false;
  clearTimeout(toastTimer);
  toastTimer=setTimeout(()=>el.hidden=true,3600);
}

function modal(title,content) {
  const el=$('modal');
  el.innerHTML=`<div class="spread heading">
    <h2 id="modal-title">${esc(title)}</h2>
    ${iconButton('close','close','Close dialog')}</div>${content}`;
  if(!el.open) el.showModal();
}

function download(name,content,type='application/json') {
  const url=URL.createObjectURL(new Blob([content],{type}));
  const a=document.createElement('a');
  a.href=url;
  a.download=name;
  document.body.append(a);
  a.click();
  a.remove();
  setTimeout(()=>URL.revokeObjectURL(url),1000);
}

function applyTheme(theme) {
  document.documentElement.dataset.theme=theme;
  storage.write('theme',theme);
  document.querySelectorAll('[data-action="theme"]').forEach(el=>{
    el.innerHTML=icon(theme==='dark'?'sun':'moon');
    el.setAttribute('aria-label',theme==='dark'?'Use light mode':'Use dark mode');
  });
}

function commonAction(action) {
  if(action==='theme') {
    applyTheme(document.documentElement.dataset.theme==='dark'?'light':'dark');
    return true;
  }
  if(action==='close') {
    $('modal').close();
    return true;
  }
  return false;
}

function showTip(target) {
  const t=target.closest('[data-tip]');
  if(!t)return;
  const el=$('tooltip');
  el.textContent=t.dataset.tip;
  el.hidden=false;
  const r=t.getBoundingClientRect();
  el.style.left=Math.max(10,Math.min(innerWidth-el.offsetWidth-10,r.left))+'px';
  const above=r.top-el.offsetHeight-10;
  el.style.top=(above>8?above:r.bottom+8)+'px';
}
document.addEventListener('mouseover',e=>showTip(e.target));
document.addEventListener('focusin',e=>showTip(e.target));
for(const ev of ['mouseout','focusout','scroll']) {
  document.addEventListener(ev,()=>$('tooltip').hidden=true,true);
}
document.addEventListener('keydown',e=>{
  if(e.key==='Escape')$('tooltip').hidden=true;
});

const results=[
  ['ROC-AUC','0.7579','0.7576'],
  ['PR-AUC','0.2390','0.2392'],
  ['Brier score','0.0680','0.0680'],
  ['Accuracy','85.30%','85.75%'],
  ['Recall','39.63%','37.81%']
];

const disparities={
  gender:[
    ['True positive rate gap',10.35,5.67],
    ['False positive rate gap',5.54,3.75],
    ['Average predicted risk gap',1.99,1.42]
  ],
  age:[
    ['True positive rate gap',42.75,43.33],
    ['False positive rate gap',21.81,20.48],
    ['Average predicted risk gap',7.19,7.13]
  ]
};

function performanceTable() {
  return table(['Test metric','Model A','Model C'],
    results.map(([m,a,c])=>[
      m,`<span class="num">${a}</span>`,`<span class="num">${c}</span>`
    ]),'Reported model test results');
}
"""

# ============================================================
# OUTPUT A — Standalone style guide
# ============================================================

GUIDE = r"""
const palette=[
  ['Background','bg'],['Surface','surface'],['Elevated','raised'],
  ['Primary text','ink'],['Secondary text','secondary'],
  ['Accent','accent'],['Accent soft','accent-soft'],
  ['Border','line'],['Chart A','chart-a'],['Chart C','chart-c']
];

const statusTokens=[
  ['Success','success'],['Verified','success'],['Low risk','success'],
  ['Warning','warning'],['Elevated risk','warning'],
  ['Review required','warning'],['Error','error'],
  ['Information','info'],['Pending','info'],
  ['Unverified',''],['Neutral',''],['Fairness alert','fairness']
];

function swatches(theme) {
  return `<div data-theme="${theme}" class="panel">
    <h3 class="mb">${theme==='dark'?'Dark':'Light'} palette</h3>
    <div class="swatches">${palette.map(([name,key])=>`
      <div class="swatch">
        <div style="background:var(--${key})"></div>
        <strong>${name}</strong><br>
        <code data-colour="${key}"></code>
      </div>`).join('')}</div></div>`;
}

function guide() {
  $('root').innerHTML=`
    <main class="guide" id="main">
      <div class="topbar">
        ${logo()}
        <div class="actions">
          <a class="btn secondary wide-only" href="fairlend-prototype.html">
            Open application ${icon('arrow')}</a>
          ${iconButton('moon','theme','Switch colour theme')}
        </div>
      </div>

      <nav class="row guide-nav" aria-label="Style guide sections">
        ${['Identity','Colour','Typography','Layout','Components','Charts','Motion','Accessibility','Tokens']
          .map(x=>`<a href="#${x.toLowerCase()}">${x}</a>`).join('')}
      </nav>

      <div class="hero" id="identity">
        <div class="eyebrow">FAIRLEND AI / Design system / Research edition</div>
        <h1 class="display">Credit decisions deserve<br>
          <span class="accent">more than a score.</span></h1>
        <p class="large muted reading">
          Understand risk. Expose disparities. Give every applicant a clearer path forward.
        </p>
        <div class="actions mt">
          <a class="btn primary" href="#principles">Explore FAIRLEND ${icon('arrow')}</a>
          <a class="btn secondary" href="fairlend-prototype.html">View the Demo</a>
        </div>
      </div>

      <section id="principles">
        <h2>01 / Brand foundation</h2>
        <div class="grid2">
          <div>
            <h3>Evidence before judgement.</h3>
            <p class="muted mt">Fairness, Accountability, Interpretability and
            Recourse in Lending. A governance and explainability layer for
            investigating model behaviour and challenging incorrect information.</p>
            <div class="panel mt">${logo()}</div>
          </div>
          ${definitions([
            ['Fairness','Measure disparities without claiming guaranteed fairness.'],
            ['Accountability','Preserve the distinction between model output and human action.'],
            ['Interpretability','Explain supported contributions, not imagined causes.'],
            ['Recourse','Make corrections and human review discoverable.'],
            ['Reliability','Present calibration and limitations together.'],
            ['Transparency','Identify provenance and missing evidence.']
          ])}
        </div>
        ${notice('Voice: direct, measured, specific. Say “Observed disparity” rather than “Discrimination confirmed”. Say “Estimated default risk” rather than “Approval probability”.')}
      </section>

      <section id="colour">
        <h2>02 / Colour architecture</h2>
        <p class="muted">Blue identifies action and Model A. Teal identifies Model C.
        Amber requests attention. Violet marks fairness investigations.
        Red is reserved for errors or genuine warnings.</p>
        <div class="stack mt">${swatches('light')}${swatches('dark')}</div>
        <h3 class="mt">Semantic states</h3>
        <div class="row mt">${statusTokens.map(([t,c])=>badge(t,c)).join('')}</div>
        <p class="caption mt">Every state includes a text label. Colour is redundant information.</p>
      </section>

      <section id="typography">
        <h2>03 / Typography</h2>
        ${[
          ['Display','<div class="display" style="font-size:44px;margin:0">Explain the outcome.</div>'],
          ['H1 / Manrope','<h1>Executive Overview</h1>'],
          ['H2','<h2>Model performance</h2>'],
          ['H3','<h3>Observed disparities</h3>'],
          ['H4','<h4>Applicant information</h4>'],
          ['Body large','<span class="large">Understand the evidence behind an estimate.</span>'],
          ['Body / Inter','Risk estimates are not lending decisions.'],
          ['Small','<span class="small">Research demonstration only.</span>'],
          ['Caption','<span class="caption">Reported test-set metrics</span>'],
          ['Eyebrow','<span class="eyebrow">Model governance</span>'],
          ['Numeric','<span class="mono large">307,511 · 0.7579 · 85.30%</span>']
        ].map(([name,sample])=>`<div class="type-row">
          <span class="caption">${name}</span><div>${sample}</div></div>`).join('')}
        <p class="muted">Use JetBrains Mono for identifiers, percentages and comparative
        numbers. Keep analytical headings smaller than marketing headlines.</p>
      </section>

      <section id="layout">
        <h2>04 / Space, grid and elevation</h2>
        <div class="grid2">
          <div>
            ${[4,8,12,16,20,24,32,40,48,64,80].map(n=>`
              <div class="row" style="margin-bottom:10px">
                <code style="width:58px">${n}px</code>
                <div style="width:${n*2}px;height:12px;background:var(--accent);
                  border-radius:var(--r1)"></div>
              </div>`).join('')}
          </div>
          ${definitions([
            ['Base unit','4 px'],
            ['Desktop','12 columns / 24 px gutter'],
            ['Container','1,500 px maximum'],
            ['Reading width','760 px maximum'],
            ['Sidebar','246 px expanded / 76 px collapsed'],
            ['Large laptop','≤ 1,180 px: simplify split layouts'],
            ['Tablet','≤ 980 px: navigation drawer'],
            ['Mobile','≤ 680 px: single-column content'],
            ['Radii','4 / 7 / 12 / 16 px'],
            ['Layer order','Content → header → scrim → navigation → feedback']
          ])}
        </div>
        <div class="grid3 mt">
          ${[1,2,3].map(n=>`<div class="panel"
            style="box-shadow:var(--shadow-${n})">
            <h4>Elevation ${n}</h4>
            <p class="muted">${['Content surface','Floating control','Modal dialog'][n-1]}</p>
          </div>`).join('')}
        </div>
      </section>

      <section id="components">
        <h2>05 / Components</h2>
        <h3>Actions</h3>
        <div class="actions mt mb">
          ${button('Primary action','sample','primary','arrow')}
          ${button('Secondary','sample')}
          ${button('Tertiary','sample','tertiary')}
          ${iconButton('plus','sample','Add example')}
          <button class="btn" disabled>Unavailable</button>
          ${button('Open modal','sample-modal')}
          ${button('Confirm action','sample-confirm')}
        </div>
        <div class="grid2">
          ${panel('Form controls',`
            <form id="sample-form" class="stack">
              ${field('Search applicant','search','','search','placeholder="Applicant ID"')}
              ${field('Reviewer name','reviewer','','text','required minlength="2"')}
              ${field('Financial amount','amount',10000,'number','min="0" required')}
              ${selectField('Review status','status',['Submitted','Under review','Resolved'])}
              ${field('Review date','date','','date')}
              <label class="field"><span>Multiple selection</span>
                <select multiple size="3">
                  <option>Income</option><option>Credit amount</option>
                  <option>Loan type</option>
                </select></label>
              <label class="check"><input type="checkbox"> Evidence received</label>
              <fieldset>
                <legend>Review priority</legend>
                <label class="check"><input type="radio" name="priority" checked> Standard</label>
                <label class="check"><input type="radio" name="priority"> Escalated</label>
              </fieldset>
              <label class="check"><input type="checkbox" role="switch"
                id="sample-switch"> Dark mode</label>
              <button class="btn primary">Validate example</button>
            </form>
          `)}
          <div class="stack">
            ${panel('Navigation',`
              <div class="crumb"><span class="muted">Workspace</span> /
                <strong>Fairness Monitor</strong></div>
              <div class="mt">
                <button class="navlink active" data-action="sample">
                  ${icon('scale')} Fairness Monitor</button>
                <button class="navlink" data-action="sample">
                  ${icon('layers')} Model Governance</button>
              </div>
              <div id="guide-tabs" class="mt">
                ${segmented([['a','Model A'],['c','Model C']],'a','guide-tab')}
              </div>
              <p id="guide-tab-text" class="small mt">Baseline model selected.</p>
            `)}
            ${panel('Context and feedback',`
              <p>Calibrated risk ${tip('A probability estimate adjusted through calibration. It is not an approval decision.')}</p>
              ${notice('A statistical difference requires contextual investigation.','fairness')}
              <div class="mt">${notice('Enter a non-negative financial amount.','error')}</div>
              <div class="mt">${empty('No results','Change the current filters.')}</div>
              <div class="stack mt"><div class="skeleton"></div>
                <div class="skeleton" style="width:68%"></div></div>
            `)}
          </div>
        </div>
        <h3 class="mt mb">Financial table</h3>
        ${performanceTable()}
        <div class="pagination">
          <span class="caption">All five reported metrics</span>
          <div class="actions"><button class="btn" disabled>Previous</button>
          <button class="btn" disabled>Next</button></div>
        </div>
        <h3 class="mt mb">Applicant profile and timeline</h3>
        ${panel('Example record · UI-001',`
          ${badge('Interface sample','info')}
          <div class="timeline mt">
            <div class="event"><strong>Submission</strong>
              <p class="small muted">Example of an applicant challenge.</p></div>
            <div class="event"><strong>Human review</strong>
              <p class="small muted">Example of reviewer documentation.</p></div>
          </div>
          <p class="caption mt">Component examples only — not historical audit events.</p>
        `)}
      </section>

      <section id="charts">
        <h2>06 / Financial visualisation</h2>
        <div class="grid2">
          ${panel('Gender disparity · 0.16',comparisonChart(disparities.gender,12))}
          ${panel('Age disparity · 0.16',comparisonChart(disparities.age,50))}
        </div>
        <p class="muted mt">Charts begin at zero. Axes and units must be visible.
        Keep model colours stable across screens. Separate scales are explicitly
        labelled. Never animate a value into an unsupported estimate.</p>
      </section>

      <section id="motion">
        <h2>07 / Motion specification</h2>
        ${table(['Interaction','Duration','Purpose'],[
          ['Hover and press','150 ms','Immediate control feedback'],
          ['Navigation','230 ms','Preserve spatial orientation'],
          ['Page entrance','230 ms','Communicate a change of context'],
          ['KPI reveal','350 ms','Establish reading order'],
          ['Chart rendering','600 ms','Reveal relative magnitude'],
          ['Modal','230 ms','Establish focus'],
          ['Reduced motion','Near-instant','Remove unnecessary movement']
        ])}
        <p class="mt mono">cubic-bezier(.22,.61,.36,1)</p>
        ${button('Replay chart entrance','replay')}
        <div id="guide-chart" class="mt">${comparisonChart(disparities.gender,12)}</div>
      </section>

      <section id="accessibility">
        <h2>08 / Accessibility and trust</h2>
        <div class="grid2">
          ${definitions([
            ['Keyboard','All actions must be keyboard reachable.'],
            ['Focus','2 px visible outline with 3 px offset.'],
            ['Motion','Respect prefers-reduced-motion.'],
            ['Target size','40 px standard controls; compact controls only where necessary.'],
            ['Forms','Persistent labels and native validity feedback.']
          ])}
          ${definitions([
            ['Tables','Real headers and controlled overflow.'],
            ['Charts','Expose exact values in readable text.'],
            ['Errors','Describe what failed and how to correct it.'],
            ['Status','Never communicate through colour alone.'],
            ['Trust','Disclose missing values, unsupported claims and research limitations.']
          ])}
        </div>
      </section>

      <section id="tokens">
        <h2>09 / Source-of-truth tokens</h2>
        <p class="muted">The design tokens below are the same declarations used by the application.</p>
        ${button('Download shared CSS','download-css','secondary','download')}
        <details class="mt"><summary>View CSS token declarations</summary>
          <pre id="token-source"></pre></details>
        <p class="caption mt">Fonts: Manrope, Inter and JetBrains Mono.
        Google Fonts is optional; local system fallbacks are included.</p>
      </section>

      <footer>FAIRLEND AI · Research demonstration · Design system</footer>
    </main>`;

  document.querySelectorAll('[data-colour]').forEach(el=>{
    el.textContent=getComputedStyle(el).getPropertyValue('--'+el.dataset.colour).trim();
  });

  $('token-source').textContent=$('shared-css').textContent.split('* { box-sizing')[0];
  applyTheme(storage.read('theme','light'));
  $('sample-switch').checked=document.documentElement.dataset.theme==='dark';
}

guide();

document.addEventListener('click',e=>{
  const target=e.target.closest('[data-action]');
  if(!target)return;
  const action=target.dataset.action;

  if(commonAction(action)) {
    $('sample-switch').checked=document.documentElement.dataset.theme==='dark';
    return;
  }

  if(action==='sample')notify('Example interaction completed.');
  if(action==='sample-modal')modal('Review information',
    `<p>This demonstration modal uses native keyboard focus management.</p>
     <div class="actions mt">${button('Done','close','primary')}</div>`);
  if(action==='sample-confirm')modal('Confirm example',
    `<p>No applicant information will be modified.</p>
    <div class="actions">${button('Cancel','close')}${button('Confirm','confirmed','primary')}</div>`);
  if(action==='confirmed') {
    $('modal').close();notify('Example confirmed.');
  }
  if(action.startsWith('guide-tab:')) {
    const key=action.split(':')[1];
    $('guide-tabs').innerHTML=segmented([['a','Model A'],['c','Model C']],key,'guide-tab');
    $('guide-tab-text').textContent=key==='a'
      ?'Baseline model selected.':'Employment-feature ablation selected.';
  }
  if(action==='replay')$('guide-chart').innerHTML=comparisonChart(disparities.gender,12);
  if(action==='download-css')download('fairlend-system.css',$('shared-css').textContent,'text/css');
});

$('sample-form').addEventListener('submit',e=>{
  e.preventDefault();notify('Example form validated.');
});
$('sample-switch').addEventListener('change',e=>applyTheme(e.target.checked?'dark':'light'));
"""

# ============================================================
# OUTPUT B — Application data and shell
# ============================================================

APP = r"""
const pages=[
  ['overview','Executive Overview','home','Workspace'],
  ['explorer','Applicant Explorer','people',''],
  ['assessment','Risk Assessment','file',''],
  ['explain','Explainability Centre','explain','Intelligence'],
  ['fairness','Fairness Monitor','scale',''],
  ['simulator','Improvement Simulator','sliders',''],
  ['appeals','Appeals & Review','review','Governance'],
  ['audit','Audit Trail','clock',''],
  ['validation','Data Validation','shield',''],
  ['governance','Model Governance','layers','']
];

const statuses=[
  'Submitted','Awaiting evidence','Under review',
  'Additional information required','Resolved','Escalated'
];

const loanTypes=['Cash loans','Revolving loans'];

// These are deterministic UI fixtures, NOT the supplied held-out cohort.
// No predictions, historical outcomes, demographics or SHAP values are generated.
function makeFixtures() {
  return Array.from({length:24},(_,i)=>({
    id:'UI-'+String(i+1).padStart(3,'0'),
    loanType:loanTypes[i%2],
    income:60000+((i*17123)%240000),
    credit:100000+((i*41391)%800000),
    annuity:8000+((i*1773)%36000),
    riskA:null,riskC:null,
    versionA:null,versionC:null,
    predictedAt:null,shapA:null,shapC:null
  }));
}

let records=makeFixtures();
let source='fixtures';
let events=storage.read('fixture-events',[]);
if(!Array.isArray(events))events=[];

const state={
  page:'overview',
  selected:records[0].id,
  q:'',loan:'',risk:'',status:'',
  sort:'id',dir:1,pageNo:1,pageSize:8,
  fairGroup:'gender',threshold:.16,
  explanation:'A',auditSearch:'',auditType:'',
  auditDate:'',reviewFilter:'',
  scenario:null,governanceTab:'performance'
};

function selected() { return records.find(r=>r.id===state.selected)||records[0]; }

function latest(id) {
  return events.find(e=>e.id===id && e.kind==='Review') || null;
}

function statusOf(id) {
  return latest(id)?.status || 'No challenge';
}

function statusBadge(status) {
  const tone=status==='Resolved'?'success':
    status==='Escalated'?'fairness':
    ['Awaiting evidence','Additional information required'].includes(status)?'warning':
    status==='No challenge'?'':'info';
  return badge(status,tone);
}

function sourceBadge() {
  return source==='fixtures'
    ?badge('Synthetic interface records','warning')
    :badge('Imported local records','info');
}

function sourceNote() {
  return source==='fixtures'
    ?notice('<strong>Interface demonstration.</strong> These 24 synthetic records are not the 100 held-out research applicants. Financial values are illustrative units. No individual model predictions are fabricated.','warning')
    :notice('<strong>Local import.</strong> Values were supplied in a local file. Their source, authenticity and model execution have not been independently verified. Imported records and their review events stay in this tab.');
}

function persistEvents() {
  if(source!=='fixtures')return true;
  return storage.write('fixture-events',events);
}

function snapshot(r) {
  return {
    riskA:r.riskA,riskC:r.riskC,
    versionA:r.versionA,versionC:r.versionC,
    predictedAt:r.predictedAt
  };
}

function appendEvent(entry) {
  const r=records.find(x=>x.id===entry.id);
  events.unshift({
    ...entry,output:r?snapshot(r):null,
    time:new Date().toISOString(),
    source:source==='fixtures'?'Synthetic UI fixture':'Local import'
  });
  return persistEvents();
}

function formatTime(iso) {
  return new Date(iso).toLocaleString('en-IN',{
    dateStyle:'medium',timeStyle:'short'
  });
}

function shell() {
  $('root').innerHTML=`
    <a class="skip" href="#main">Skip to content</a>
    <aside class="sidebar" id="sidebar" aria-label="Application navigation">
      <div class="spread">
        ${logo()}
        <div class="mobile">${iconButton('close','drawer-close','Close navigation')}</div>
      </div>
      <nav id="navigation"></nav>
      <div class="sidefoot">
        <div class="eyebrow">Environment</div>
        <div style="margin:9px 0">${badge('Research demo','info')}</div>
        <div class="caption">Local workspace<br>No live lending decisions</div>
      </div>
    </aside>
    <button class="scrim" data-action="drawer-close" aria-label="Close navigation"></button>
    <div class="workspace" id="workspace">
      <header class="topbar">
        <div class="crumb">
          ${iconButton('menu','drawer-open','Open navigation','mobile')}
          ${iconButton('collapse','collapse','Collapse or expand sidebar','desktop')}
          <span class="muted">Workspace</span><span class="divider quiet">/</span>
          <strong id="crumb"></strong>
        </div>
        <div class="actions">
          <span class="wide-only">${badge('Research demonstration','info')}</span>
          ${iconButton('upload','import','Import applicant records')}
          ${iconButton('moon','theme','Switch colour theme')}
        </div>
      </header>
      <main id="main" tabindex="-1"></main>
    </div>`;
  renderNavigation();
  applyTheme(storage.read('theme','light'));
  document.body.classList.toggle('collapsed',storage.read('collapsed',false));
  syncDrawer();
}

function renderNavigation() {
  $('navigation').innerHTML=pages.map(([id,name,symbol,group])=>`
    ${group?`<div class="navgroup eyebrow">${group}</div>`:''}
    <button type="button" class="navlink ${state.page===id?'active':''}"
      data-action="go:${id}" title="${esc(name)}"
      aria-label="${esc(name)}" ${state.page===id?'aria-current="page"':''}>
      ${icon(symbol)}<span class="navtext">${esc(name)}</span>
    </button>`).join('');
}

function syncDrawer() {
  const small=matchMedia('(max-width:980px)').matches;
  const open=document.body.classList.contains('drawer');
  $('sidebar').inert=small&&!open;
  $('workspace').inert=small&&open;
  if(!small)document.body.classList.remove('drawer');
}

function drawer(open) {
  document.body.classList.toggle('drawer',open);
  syncDrawer();
  if(open)$('sidebar').querySelector('[data-action="drawer-close"]').focus();
  else if(matchMedia('(max-width:980px)').matches)
    document.querySelector('[data-action="drawer-open"]').focus();
}

function header(title,subtitle,action='',category='Research workspace') {
  return `<div class="pagehead">
    <div><div class="eyebrow">${esc(category)}</div>
      <h1>${esc(title)}</h1><p class="muted">${subtitle}</p>
    </div>
    ${action?`<div class="actions">${action}</div>`:''}
  </div>`;
}

function recordSelector() {
  return `<div class="spread">
    <div style="min-width:190px">${selectField('Active record','active-record',
      records.map(r=>[r.id,r.id]),state.selected,'id="active-record"')}</div>
    ${sourceBadge()}
  </div>`;
}

function recordActions() {
  return `<div class="actions">
    ${button('Assessment','go:assessment','secondary')}
    ${button('Explanations','go:explain','secondary')}
    ${button('Simulator','go:simulator','secondary')}
    ${button('Human review','go:appeals','secondary')}
  </div>`;
}

function timeline(items,limit=Infinity) {
  if(!items.length)return empty('No recorded activity',
    'Actions taken in this workspace will appear here.');
  return `<div class="timeline">${items.slice(0,limit).map(e=>`
    <div class="event">
      <time datetime="${esc(e.time)}">${esc(formatTime(e.time))}</time>
      <strong>${esc(e.id)} · ${esc(e.status||e.kind)}</strong>
      <p class="small muted wrap">${esc(e.notes||e.explanation||e.message||'')}</p>
      ${e.reviewer?`<span class="caption">Reviewer: ${esc(e.reviewer)}</span>`:''}
    </div>`).join('')}</div>`;
}

function activeReviews() {
  return records.map(r=>latest(r.id)).filter(e=>e&&e.status!=='Resolved');
}

function riskDistribution() {
  const scored=records.filter(r=>r.riskA!=null);
  if(!scored.length)return empty('Risk distribution unavailable',
    'Import genuine Model A probabilities to display a predicted-risk distribution.');
  const bins=[0,.05,.1,.16,.25,.5,1.000001];
  return `<p class="caption">Model A · ${scored.length} imported probabilities</p>
    <div class="stack mt">${bins.slice(0,-1).map((b,i)=>{
      const n=scored.filter(r=>r.riskA>=b&&r.riskA<bins[i+1]).length;
      return `<div><div class="spread small"><span>${Math.round(b*100)}–
        ${Math.min(100,Math.round(bins[i+1]*100))}%</span><span class="mono">${n}</span></div>
        <div class="track"><div class="bar" style="--amount:${n/scored.length*100}%;
        --bar-color:var(--chart-a)"></div></div></div>`;
    }).join('')}</div>
    <p class="caption mt">Intervals include the lower bound; the last includes 100%.</p>`;
}
"""

# ============================================================
# Pages 1–3
# ============================================================

APP += r"""
function overview() {
  const queue=activeReviews();

  return `
    ${header('Executive Overview',
      'Home Credit Default Risk · Historical consumer lending research',
      button('Explore applicants','go:explorer','primary','arrow'),
      '01 / Portfolio intelligence')}

    ${notice('<strong>Research demonstration.</strong> Neither research dataset represents Indian MSME lending. These results have not been validated for that population.','warning')}

    <div class="kpis">
      ${kpi('Historical records','307,511','Home Credit · application_train.csv')}
      ${kpi('Model A · ROC-AUC','0.7579','Reported test result')}
      ${kpi('Model C · ROC-AUC','0.7576','Reported test result')}
      ${kpi('Human review queue',String(queue.length),'Open local challenges')}
    </div>

    <div class="split">
      ${panel('Model performance',
        performanceTable()+`
        <p class="caption mt">Calibrated LightGBM experiments. A single metric does not
        establish deployment suitability.</p>`,
        button('Governance','go:governance','tertiary compact','arrow'))}

      ${panel('Research data',`
        ${definitions([
          ['Primary dataset','Home Credit'],
          ['Original columns','<span class="mono">122</span>'],
          ['Non-default records','<span class="mono">282,686</span>'],
          ['Default records','<span class="mono">24,825</span>']
        ])}
        <div class="distribution" role="img" aria-label="282686 non-default records and 24825 default records">
          <span style="width:${282686/307511*100}%;background:var(--chart-a)"></span>
          <span style="width:${24825/307511*100}%;background:var(--chart-c)"></span>
        </div>
        <div class="spread small">
          <span>Non-default · ${percent(282686/307511)}</span>
          <span>Default · ${percent(24825/307511)}</span>
        </div>
        <p class="caption mt">Historical target distribution, not predicted risk.</p>
        <hr>
        <div class="spread"><span>Model A & C results</span>${badge('Reported','success')}</div>
        <div class="spread mt"><span>Local inference</span>${badge('Not connected','warning')}</div>
      `)}
    </div>

    <div class="spread">
      <div><div class="eyebrow">Fairness monitoring</div>
        <h2>Observed disparities</h2></div>
      ${button('Investigate disparities','go:fairness','secondary','arrow')}
    </div>

    <div class="grid2">
      ${panel('Gender · test set',comparisonChart(disparities.gender,12),
        badge('Threshold 0.16','info'))}
      ${panel('Age groups · test set',comparisonChart(disparities.age,50),
        badge('Requires investigation','fairness'))}
    </div>

    ${notice('<strong>Interpret in context.</strong> Model C reduces the reported gender gaps, but its age-group TPR gap increases from 42.75 to 43.33 percentage points. These differences do not establish discrimination or causality.','fairness')}

    <div class="grid2">
      ${panel('Predicted risk distribution',riskDistribution(),
        button('Import','import','tertiary compact','upload'))}
      ${panel('Applicant review queue',
        queue.length?timeline(queue,4):
        empty('No open challenges','Submit a local appeal to begin a review workflow.'),
        button('Review workspace','go:appeals','tertiary compact','arrow'))}
    </div>

    ${panel('Recent system activity',timeline(events,4),
      button('Audit trail','go:audit','tertiary compact','arrow'))}

    <div class="spread">
      <span class="caption">Applicant workspace: ${source==='fixtures'?'synthetic UI fixtures':'local import'}.</span>
      <div class="actions">
        ${button('Data validation','go:validation','tertiary')}
        ${button('Explainability','go:explain','tertiary')}
      </div>
    </div>`;
}

function filteredRecords() {
  return records.filter(r=>{
    if(!r.id.toLowerCase().includes(state.q.toLowerCase().trim()))return false;
    if(state.loan&&r.loanType!==state.loan)return false;
    if(state.status&&statusOf(r.id)!==state.status)return false;
    if(state.risk==='missing'&&r.riskA!=null)return false;
    if(state.risk==='below'&&(r.riskA==null||r.riskA>=.16))return false;
    if(state.risk==='above'&&(r.riskA==null||r.riskA<.16))return false;
    if(state.risk==='high'&&(r.riskA==null||r.riskA<.25))return false;
    return true;
  }).sort((a,b)=>{
    const x=a[state.sort],y=b[state.sort];
    if(x==null&&y==null)return 0;
    if(x==null)return 1;
    if(y==null)return -1;
    return (typeof x==='number'?x-y:String(x).localeCompare(String(y)))*state.dir;
  });
}

function explorerResults() {
  const list=filteredRecords();
  const count=Math.max(1,Math.ceil(list.length/state.pageSize));
  state.pageNo=Math.max(1,Math.min(count,state.pageNo));
  const start=(state.pageNo-1)*state.pageSize;
  const slice=list.slice(start,start+state.pageSize);

  function sortable(label,key) {
    return `<button type="button" class="sort" data-action="sort:${key}">
      ${label} ${state.sort===key?(state.dir===1?'↑':'↓'):'↕'}</button>`;
  }

  const entries=slice.map(r=>[
    `<button class="btn tertiary compact mono" data-action="record:${esc(r.id)}">${esc(r.id)}</button>`,
    esc(r.loanType),
    `<span class="num">${number(r.income)}</span>`,
    `<span class="num">${number(r.credit)}</span>`,
    `<span class="num">${percent(r.riskA)}</span>`,
    `<span class="num">${percent(r.riskC)}</span>`,
    `<span class="num">${r.riskA!=null&&r.riskC!=null?signed((r.riskC-r.riskA)*100):'—'}</span>`,
    statusBadge(statusOf(r.id)),
    button('Open','record:'+r.id,'tertiary compact','arrow')
  ]);

  return `
    <div class="spread mb">
      <h3>Applicant records</h3>
      <span class="caption" role="status">${list.length} matching records</span>
    </div>
    ${entries.length?table([
      sortable('Applicant ID','id'),'Loan type',
      sortable('Income','income'),sortable('Credit amount','credit'),
      sortable('A risk','riskA'),sortable('C risk','riskC'),
      'C − A','Review status','Action'
    ],entries,'Applicant directory'):
    empty('No matching records','Clear filters or import a file with the required predictions.')}
    <div class="pagination">
      <span class="caption">${list.length?start+1:0}–${Math.min(start+state.pageSize,list.length)} of ${list.length}</span>
      <div class="actions">
        <button class="btn secondary compact" data-action="prev" ${state.pageNo<=1?'disabled':''}>Previous</button>
        <span class="mono small">${state.pageNo} / ${count}</span>
        <button class="btn secondary compact" data-action="next" ${state.pageNo>=count?'disabled':''}>Next</button>
      </div>
    </div>`;
}

function explorer() {
  return `
    ${header('Applicant Explorer',
      'Search and investigate individual records without converting model output into a lending decision.',
      button('Import records','import','primary','upload'),'02 / Applicant intelligence')}
    ${sourceNote()}
    <section class="panel">
      <div class="filters" id="directory-filters">
        <label class="field search"><span>Applicant ID</span>
          <input type="search" id="record-search" value="${esc(state.q)}" placeholder="Search by ID"></label>
        ${selectField('Loan type','loan',[['','All loan types'],
          ...new Set(records.map(r=>r.loanType))],state.loan)}
        ${selectField('Model A risk','risk',[
          ['','Any risk'],['below','Below 16%'],['above','16% or above'],
          ['high','25% or above'],['missing','Not available']
        ],state.risk)}
        ${selectField('Review status','status',[['','All statuses'],'No challenge',...statuses],state.status)}
        ${button('Reset','reset-filter','tertiary')}
      </div>
    </section>
    <section class="panel" id="directory-results">${explorerResults()}</section>
    <p class="caption">Financial values use the record's source units. A dash indicates
    unavailable information, not a zero-risk estimate. Risk differences are in percentage points.</p>`;
}

function riskCategory(v) {
  if(v==null)return badge('Not available');
  return v>=.16?badge('At / above 0.16','warning'):badge('Below 0.16','info');
}

function assessment() {
  const r=selected();
  const review=latest(r.id);
  const issues=checkRecord(r);
  const difference=r.riskA!=null&&r.riskC!=null?(r.riskC-r.riskA)*100:null;

  return `
    ${header('Individual Risk Assessment',
      'Review the record, available estimates and challenge history.',
      button('Open review','go:appeals','primary','review'),'03 / Applicant intelligence')}
    ${recordSelector()}
    ${sourceNote()}

    <div class="spread">
      <div><div class="eyebrow">Applicant record</div>
        <h2 class="mono">${esc(r.id)}</h2></div>
      ${statusBadge(statusOf(r.id))}
    </div>
    <div class="kpis">
      ${kpi('Model A risk',percent(r.riskA),'Estimated default risk')}
      ${kpi('Model C risk',percent(r.riskC),'Estimated default risk')}
      ${kpi('Difference',signed(difference),'Model C minus Model A')}
      ${kpi('Record checks',String(issues.length),'Local quality issues')}
    </div>
    ${notice('<strong>Prediction ≠ decision.</strong> A default-risk probability is not an approval probability. No lending decision is generated here.')}

    <div class="grid2">
      ${panel('Financial profile',definitions([
        ['Applicant ID',`<span class="mono">${esc(r.id)}</span>`],
        ['Loan type',esc(r.loanType)],
        ['Income',`<span class="mono">${number(r.income)}</span>`],
        ['Credit amount',`<span class="mono">${number(r.credit)}</span>`],
        ['Annuity',`<span class="mono">${number(r.annuity)}</span>`],
        ['Format checks',issues.length?badge('Issues detected','warning'):badge('Checks passed','success')],
        ['Identity / documents',badge('Not verified')]
      ]),button('Validate','go:validation','tertiary compact'))}

      ${panel('Prediction context',`
        ${definitions([
          ['Model A category',riskCategory(r.riskA)],
          ['Model C category',riskCategory(r.riskC)],
          ['Reference threshold','<span class="mono">0.16</span> · research audit'],
          ['Model A version',esc(r.versionA||'Not supplied')],
          ['Model C version',esc(r.versionC||'Not supplied')],
          ['Prediction timestamp',esc(r.predictedAt||'Not supplied')]
        ])}
        <p class="caption mt">Both research models use calibrated probabilities.
        Calibration curves, uncertainty intervals and record-specific reliability
        estimates were not supplied.</p>
      `)}
    </div>

    ${panel('Model comparison',
      r.riskA!=null&&r.riskC!=null?
        comparisonChart([['Estimated default probability',r.riskA*100,r.riskC*100]],100,'%'):
        empty('Individual estimates unavailable','Import actual saved probabilities from the inference pipeline.'))}

    <div class="grid2">
      ${panel('Important contributing features',
        r.shapA?.length||r.shapC?.length?
          `<p>Imported contributions are available in the Explainability Centre.</p>`:
          empty('SHAP output unavailable','No feature-level explanations have been inferred from financial values.'),
        button('Explanations','go:explain','tertiary compact','arrow'))}
      ${panel('Challenge and human review',`
        ${definitions([
          ['Challenge',statusBadge(statusOf(r.id))],
          ['Reviewer',esc(review?.reviewer||'Unassigned')],
          ['Evidence',esc(review?.evidence||'Not recorded')],
          ['Resolution',esc(review?.resolution||'Not recorded')]
        ])}
      `,button('Review','go:appeals','tertiary compact','arrow'))}
    </div>
    ${recordActions()}`;
}
"""

# ============================================================
# Pages 4–6
# ============================================================

APP += r"""
function shapChart(items) {
  if(!items?.length)return empty('Explanation unavailable',
    'Load genuine SHAP contributions exported from the relevant model.');
  const sorted=[...items].sort((a,b)=>Math.abs(b.value)-Math.abs(a.value));
  const max=Math.max(...sorted.map(s=>Math.abs(s.value)),1e-12);

  return `<div class="stack">${sorted.map(item=>`
    <div>
      <div class="spread small">
        <strong>${esc(item.feature)}</strong>
        <span class="mono">${item.value>0?'+':''}${item.value.toPrecision(5)}</span>
      </div>
      <div class="track mt" style="display:flex;position:relative;margin-top:7px">
        <div style="position:absolute;left:50%;height:100%;border-left:1px solid var(--ink)"></div>
        <div class="bar" style="position:absolute;
          ${item.value>=0?'left':'right'}:50%;
          --amount:${Math.abs(item.value)/max*50}%;
          --bar-color:var(--chart-${item.value>=0?'a':'c'});
          transform-origin:${item.value>=0?'left':'right'}"></div>
      </div>
      <div class="caption">${item.value>0?'Positive contribution':
        item.value<0?'Negative contribution':'Zero contribution'}</div>
    </div>`).join('')}</div>`;
}

function explain() {
  const r=selected();
  const items=state.explanation==='A'?r.shapA:r.shapC;
  const other=state.explanation==='A'?r.shapC:r.shapA;
  return `
    ${header('Explainability Centre',
      'Inspect feature contributions without confusing association with causation.',
      '','04 / Model interpretation')}
    ${recordSelector()}
    ${notice('<strong>SHAP measures model feature contributions, not causal effects.</strong> An explanation is not proof that changing a feature will change a real-world outcome.','info')}

    ${panel('Global feature importance',
      empty('Global SHAP summary not supplied',
        'A validated global explanation requires an appropriate reference sample and aggregated model-specific SHAP values.'))}

    <div class="spread">
      <div><div class="eyebrow">Individual explanation</div><h2 class="mono">${esc(r.id)}</h2></div>
      ${segmented([['A','Model A'],['C','Model C']],state.explanation,'explanation')}
    </div>

    <div class="grid2">
      ${panel('Model '+state.explanation+' · contributions',shapChart(items))}
      ${panel('Model '+(state.explanation==='A'?'C':'A')+' · comparison',shapChart(other))}
    </div>

    ${panel('Plain-language interpretation',
      items?.length?`
        <p>The imported explanation contains ${items.length} feature contributions.
        ${items.filter(x=>x.value>0).length} are positive and
        ${items.filter(x=>x.value<0).length} are negative relative to its SHAP baseline.</p>
        <p class="muted">These signs describe model output, not independent causes.
        The output space and reference baseline must be checked before interpreting
        them as changes in probability.</p>`:
        empty('No supported explanation available',
          'FAIRLEND will not generate speculative reasons for an individual prediction.'))}

    ${panel('Explanation quality and limitations',definitions([
      ['Explanation source',items?.length?'Locally imported · unverified':'No explanation file'],
      ['Output scale','Not independently established'],
      ['Reference baseline','Not supplied'],
      ['Explanation confidence','Not quantified'],
      ['Causal interpretation','Not supported'],
      ['Employment features','Model C excludes four employment-related inputs.']
    ]))}
    ${recordActions()}`;
}

function fairnessResults() {
  if(Math.abs(state.threshold-.16)>.000001) {
    return `${notice('The supplied audit contains results at 0.16 only. This threshold has not been evaluated. No recalculated fairness metrics are available.','warning')}
    ${empty('Threshold-specific evaluation required',
      'Recompute metrics with the held-out outcomes, group metadata and calibrated predictions.')}`;
  }

  const group=state.fairGroup;
  const data=disparities[group];
  const title=group==='gender'?'Gender':'Age-group';
  return `
    <div class="grid2">
      ${panel(title+' disparities',comparisonChart(data,group==='gender'?12:50),
        badge('Observed disparity','fairness'))}
      ${panel('Change in observed gaps',`
        ${table(['Metric','C − A'],data.map(([m,a,c])=>[
          esc(m),`<span class="mono">${signed(c-a)}</span>`
        ]))}
        <p class="small muted mt">${group==='gender'?
          'Model C reduces all three reported gender gaps. This does not imply that the model is fair.':
          'Model C increases the age-group TPR gap while reducing the reported FPR and average-risk gaps.'}</p>
        ${notice('The same numerical threshold does not guarantee equivalent operating points.','info')}
      `)}
    </div>

    ${panel('Reported test-set disparity metrics',
      table(['Metric','Model A gap','Model C gap','Reported basis'],
        data.map(([m,a,c])=>[
          esc(m),`<span class="mono">${a.toFixed(2)} pp</span>`,
          `<span class="mono">${c.toFixed(2)} pp</span>`,'Test comparison'
        ]).concat([
          ['False negative rate','—','—','Not separately reported'],
          ['Actual default rate','—','—','Group data required'],
          ['Calibration gap','—','—','Group data required'],
          ['Predicted positive rate','—','—','Group data required'],
          ['Group sample sizes','—','—','Not supplied']
        ])))}

    ${panel('Group-level audit',
      empty('Group-level values unavailable',
        'The reported gaps do not identify individual group rates, group sample sizes or confidence intervals.'))}

    ${panel('Historical audit trend',
      empty('No historical audit series',
        'The available evidence contains one reported comparison, not a time series.'))}`;
}

function fairness() {
  return `
    ${header('Fairness Monitor',
      'Investigate differences across groups and compare the consequences of model design.',
      badge('Requires investigation','fairness'),'05 / Fairness and accountability')}

    ${notice('<strong>Statistical comparison, not a discrimination finding.</strong> Group outcomes can reflect sample composition, historical selection, label quality and model behaviour. Investigate context before drawing conclusions.','fairness')}

    <section class="panel">
      <div class="grid2">
        <div>
          <div class="eyebrow mb">Audit dimension</div>
          ${segmented([['gender','Gender'],['age','Age groups']],state.fairGroup,'fair-group')}
          <p class="caption mt">Model A versus Model C · historical test set</p>
        </div>
        <div>
          <div class="spread">
            <label for="threshold"><strong>Research threshold</strong></label>
            <output class="mono" id="threshold-output">${state.threshold.toFixed(2)}</output>
          </div>
          <input id="threshold" type="range" min="0.01" max="0.50"
            step="0.01" value="${state.threshold}">
          <div class="spread">
            <span class="caption">Reported comparison: 0.16</span>
            ${button('Reset to 0.16','threshold-reset','tertiary compact')}
          </div>
        </div>
      </div>
    </section>
    <div class="stack" id="fairness-results" aria-live="polite">${fairnessResults()}</div>
    ${panel('How to read these metrics',`
      <details><summary>True positive rate and false negative rate</summary>
        TPR is the share of historical default cases classified as positive.
        FNR is the share missed at the chosen threshold.</details>
      <details><summary>False positive rate</summary>
        The share of non-default cases classified as positive. A positive prediction
        indicates the model's default class, not a loan approval.</details>
      <details><summary>Average predicted risk and calibration</summary>
        Compare average estimates with observed outcomes in appropriate groups.
        Differences require adequate sample sizes and uncertainty analysis.</details>
      <details><summary>Percentage points and context</summary>
        A gap is an absolute difference in rates. Reported differences alone do not
        establish statistical significance, discrimination or a causal mechanism.</details>
    `)}`;
}

function simulator() {
  const r=selected();
  const s=state.scenario?.id===r.id?state.scenario:r;
  return `
    ${header('Improvement Simulator',
      'Prepare a hypothetical financial scenario for model-based sensitivity analysis.',
      '','06 / Recourse exploration')}
    ${recordSelector()}

    ${notice('<strong>Scenario editor only.</strong> Trained model artifacts and the preprocessing pipeline are not connected. Editing financial inputs cannot produce a valid new risk estimate.','warning')}

    <div class="grid2">
      ${panel('Hypothetical financial inputs',`
        <form id="scenario-form" class="stack">
          ${field('Income · source units','income',s.income??'','number','required min="0" step="any"')}
          ${field('Loan / credit amount · source units','credit',s.credit??'','number','required min="0" step="any"')}
          ${field('Annuity · source units','annuity',s.annuity??'','number','required min="0" step="any"')}
          <p class="caption">Only financial fields are editable. Protected attributes
          cannot be modified. Model compatibility must be confirmed before inference.</p>
          <div class="actions">
            <button class="btn primary">Preview scenario</button>
            ${button('Reset values','scenario-reset')}
          </div>
        </form>
      `)}
      ${panel('Model sensitivity',`
        ${table(['Model','Original','Modified','Change'],[
          ['Model A',percent(r.riskA),'—','—'],
          ['Model C',percent(r.riskC),'—','—']
        ])}
        <div class="mt">${empty('Inference unavailable',
          'The modified input vector must pass through the actual preprocessing, LightGBM and calibration pipeline.')}</div>
      `)}
    </div>

    <section id="scenario-preview">
      ${scenarioPreview()}
    </section>

    ${notice('<strong>This is a model-based sensitivity estimate, not a causal guarantee or loan approval prediction.</strong> No estimate has been generated in this offline prototype. Do not compromise working capital or financial stability merely to manipulate a model score.','warning')}
    ${recordActions()}`;
}

function scenarioPreview() {
  const r=selected();
  const s=state.scenario;
  if(!s||s.id!==r.id)return empty('No scenario prepared',
    'Edit the financial inputs and select Preview scenario to compare the values.');
  return panel('Original and hypothetical inputs',
    table(['Financial feature','Original','Hypothetical','Input change'],
      [['Income','income'],['Credit amount','credit'],['Annuity','annuity']]
      .map(([label,key])=>[
        label,number(r[key]),number(s[key]),
        r[key]==null?'—':number(s[key]-r[key])
      ]))+
      '<p class="caption mt">These are arithmetic input differences only, not model predictions.</p>');
}
"""

# ============================================================
# Pages 7–10
# ============================================================

APP += r"""
function appeals() {
  const r=selected();
  const review=latest(r.id);
  const history=events.filter(e=>e.id===r.id&&e.kind==='Review');
  const cases=records.filter(x=>latest(x.id)&&
    (!state.reviewFilter||statusOf(x.id)===state.reviewFilter));

  return `
    ${header('Appeals & Human Review',
      'Contest incorrect information, document evidence and request human investigation.',
      button('Submit appeal','appeal-new','primary','plus'),'07 / Contestability')}

    ${recordSelector()}
    ${notice('Use fictional information only. This prototype does not authenticate reviewers, upload documents or contact a lending institution. Local review notes are not training labels.','warning')}

    <div class="grid2">
      ${panel('Active record · '+esc(r.id),`
        ${definitions([
          ['Review status',statusBadge(statusOf(r.id))],
          ['Contested field',esc(review?.field||'Not recorded')],
          ['Evidence status',esc(review?.evidence||'Not recorded')],
          ['Assigned reviewer',esc(review?.reviewer||'Unassigned')],
          ['Applicant explanation',`<span class="wrap">${esc(review?.explanation||'Not submitted')}</span>`],
          ['Reviewer notes',`<span class="wrap">${esc(review?.notes||'Not recorded')}</span>`],
          ['Resolution',`<span class="wrap">${esc(review?.resolution||'Not recorded')}</span>`]
        ])}
        <div class="actions mt">
          ${review?button('Update review','review-edit','primary','review'):button('Start appeal','appeal-new','primary')}
          ${review&&review.status!=='Resolved'&&review.status!=='Escalated'?
            button('Escalate','review-escalate'):''}
        </div>
      `)}
      ${panel('Decision history',timeline(history))}
    </div>

    ${panel('Review queue',
      cases.length?table(['Applicant','Status','Reviewer','Last update','Action'],
        cases.map(x=>{
          const e=latest(x.id);
          return [esc(x.id),statusBadge(e.status),esc(e.reviewer||'Unassigned'),
            esc(formatTime(e.time)),button('Review','review-record:'+x.id,'tertiary compact')];
        })):empty('No matching challenges','Submit a challenge or change the review filter.'),
      selectField('Filter cases','review-filter',[['','All cases'],...statuses],
        state.reviewFilter,'id="review-filter"'))}
    <p class="caption">${source==='fixtures'?
      'Fixture review history uses browser storage when available.':
      'Imported record review history is kept in memory for this tab only.'}
      Human corrections require independent validation before any training use.</p>`;
}

function appealModal() {
  const r=selected();
  const current=latest(r.id);
  if(current&&current.status!=='Resolved') {
    modal('Open challenge already exists',
      `<p>${esc(r.id)} already has an active challenge. Update the existing case instead.</p>
      ${button('Update review','review-edit','primary')}`);
    return;
  }
  modal('Submit an appeal',`
    <form id="appeal-form">
      <div class="spread"><strong class="mono">${esc(r.id)}</strong>${sourceBadge()}</div>
      ${selectField('Incorrect information','field',
        ['Income','Credit amount','Annuity','Loan type','Other information'])}
      <label class="field"><span>Applicant explanation</span>
        <textarea name="explanation" required minlength="10" maxlength="2000"
          placeholder="Describe what is incorrect and what should be investigated."></textarea></label>
      ${selectField('Supporting evidence','evidence',
        ['Not supplied','Available on request','Provided outside prototype'])}
      <label class="check"><input type="checkbox" required>
        I am using fictional or appropriately de-identified information.</label>
      ${notice('This action creates a local review event only. No lender will receive it.')}
      <div class="actions">
        <button class="btn primary">Submit locally</button>${button('Cancel','close')}
      </div>
    </form>`);
}

function reviewModal(escalate=false) {
  const r=selected(),e=latest(r.id);
  if(!e)return;
  modal('Update human review',`
    <form id="review-form">
      <div class="spread"><strong class="mono">${esc(r.id)}</strong>${statusBadge(e.status)}</div>
      ${field('Assigned reviewer','reviewer',e.reviewer||'','text','required minlength="2" maxlength="100"')}
      ${selectField('Review status','status',statuses,escalate?'Escalated':e.status)}
      ${selectField('Evidence status','evidence',[
        'Not supplied','Available on request','Provided outside prototype',
        'Requested','Received outside prototype','Reviewed outside prototype',
        'Insufficient evidence'
      ],e.evidence)}
      <label class="field"><span>Reviewer notes and rationale</span>
        <textarea name="notes" required minlength="5" maxlength="3000">${esc(e.notes||'')}</textarea></label>
      <label class="field"><span>Proposed input correction (not applied to model)</span>
        <textarea name="correction" maxlength="1500">${esc(e.correction||'')}</textarea></label>
      <label class="field"><span>Resolution / human decision (required when resolved)</span>
        <textarea name="resolution" maxlength="2000">${esc(e.resolution||'')}</textarea></label>
      <p class="caption">Document evidence and uncertainty. A human review does not
      automatically constitute ground truth or a lending decision.</p>
      <div class="actions"><button class="btn primary">Save review</button>
        ${button('Cancel','close')}</div>
    </form>`);
}

function filteredEvents() {
  return events.filter(e=>{
    if(state.auditType&&e.kind!==state.auditType)return false;
    if(state.auditDate&&e.time.slice(0,10)!==state.auditDate)return false;
    const text=[e.id,e.kind,e.reviewer,e.status,e.notes,e.explanation,e.correction]
      .join(' ').toLowerCase();
    return text.includes(state.auditSearch.toLowerCase().trim());
  });
}

function auditResults() {
  const list=filteredEvents();
  return `
    <div class="spread mb">
      <h3>Recorded events</h3><span class="caption" role="status">${list.length} events</span>
    </div>
    ${list.length?table(['Timestamp','Applicant','Event','Status','Reviewer','Details'],
      list.map(e=>[
        `<span class="small">${esc(formatTime(e.time))}</span>`,
        `<span class="mono">${esc(e.id)}</span>`,
        esc(e.kind),e.status?statusBadge(e.status):'—',
        esc(e.reviewer||'—'),
        button('Inspect','event:'+events.indexOf(e),'tertiary compact')
      ])):empty('No matching audit events','Complete a review action or adjust the audit filters.')}
    ${list.length?`<hr><h3 class="mb">Timeline</h3>${timeline(list)}`:''}`;
}

function audit() {
  return `
    ${header('Audit Trail',
      'Trace locally recorded appeals, review updates and input correction proposals.',
      button('Export JSON','export','primary','download'),'08 / Accountability')}
    ${notice('This browser-based log is editable local storage, not an immutable production audit ledger. It contains only recorded workspace actions; no historical events are invented.','warning')}
    <section class="panel">
      <div class="filters">
        <label class="field search"><span>Search audit records</span>
          <input type="search" id="audit-search" value="${esc(state.auditSearch)}"
            placeholder="ID, reviewer, status or notes"></label>
        ${selectField('Event type','audit-type',[['','All events'],'Review','Import'],
          state.auditType,'id="audit-type"')}
        ${field('Event date · UTC','audit-date',state.auditDate,'date','id="audit-date"')}
        ${button('Reset','audit-reset','tertiary')}
      </div>
    </section>
    <section class="panel" id="audit-results">${auditResults()}</section>`;
}

function inspectEvent(index) {
  const e=events[index];
  if(!e)return;
  const out=e.output||{};
  modal('Audit event details',definitions([
    ['Applicant ID',esc(e.id)],
    ['Event timestamp',esc(e.time)],
    ['Source',esc(e.source)],
    ['Event type',esc(e.kind)],
    ['Original Model A output',percent(out.riskA)],
    ['Original Model C output',percent(out.riskC)],
    ['Model A version',esc(out.versionA||'Not supplied')],
    ['Model C version',esc(out.versionC||'Not supplied')],
    ['Prediction timestamp',esc(out.predictedAt||'Not supplied')],
    ['Challenge field',esc(e.field||'—')],
    ['Applicant explanation',esc(e.explanation||'—')],
    ['Review status',esc(e.status||'—')],
    ['Human reviewer',esc(e.reviewer||'—')],
    ['Notes / reason',esc(e.notes||e.message||'—')],
    ['Evidence',esc(e.evidence||'—')],
    ['Proposed correction',esc(e.correction||'—')],
    ['Resolution',esc(e.resolution||'—')]
  ])+`<div class="actions mt">${button('Close','close')}</div>`);
}

function checkRecord(r) {
  const issues=[];
  if(typeof r.id!=='string'||!r.id.trim())issues.push('Missing applicant ID');
  if(!r.loanType)issues.push('Missing loan type');
  else if(!loanTypes.includes(r.loanType))issues.push('Unsupported loan category');
  for(const key of ['income','credit','annuity']) {
    if(r[key]==null)issues.push('Missing '+key);
    else if(!Number.isFinite(r[key]))issues.push('Invalid '+key+' format');
    else if(r[key]<0)issues.push('Negative '+key);
  }
  for(const key of ['riskA','riskC']) {
    if(r[key]!=null&&(!Number.isFinite(r[key])||r[key]<0||r[key]>1))
      issues.push('Out-of-range probability: '+key);
  }
  if(r.credit===0&&r.annuity>0)issues.push('Positive annuity with zero credit');
  if(r.predictedAt&&!Number.isFinite(Date.parse(r.predictedAt)))
    issues.push('Invalid prediction timestamp');
  return issues;
}

function qualitySummary() {
  const seen=new Set(),duplicates=[];
  const issues=[];
  for(const r of records) {
    if(seen.has(r.id))duplicates.push(r.id);
    seen.add(r.id);
    for(const issue of checkRecord(r))issues.push([r.id,issue]);
  }
  const missingScores=records.filter(r=>r.riskA==null||r.riskC==null).length;

  return `
    <div class="kpis">
      ${kpi('Records checked',String(records.length),'Current local collection')}
      ${kpi('Quality issues',String(issues.length),'Record-level checks')}
      ${kpi('Duplicate IDs',String(duplicates.length),'Exact ID matching')}
      ${kpi('Incomplete scores',String(missingScores),'A or C not available')}
    </div>

    ${panel('Validation coverage',table(['Check','Result','Scope'],[
      ['Missing financial values',badge(String(issues.filter(x=>x[1].startsWith('Missing')).length)+' issues'),
        'Income, credit, annuity and loan type'],
      ['Invalid formats',badge(String(issues.filter(x=>x[1].startsWith('Invalid')).length)+' issues'),
        'Numeric fields and timestamps'],
      ['Out-of-range values',badge(String(issues.filter(x=>/Negative|Out-of-range/.test(x[1])).length)+' issues'),
        'Non-negative financial inputs and probability bounds'],
      ['Inconsistent fields',badge(String(issues.filter(x=>x[1].includes('annuity with')).length)+' flags'),
        'Positive annuity with zero credit'],
      ['Unsupported categories',badge(String(issues.filter(x=>x[1].includes('Unsupported')).length)+' flags'),
        'Limited two-category interface schema'],
      ['Duplicate records',badge(String(duplicates.length)+' duplicate IDs'),
        'Identifier comparison only'],
      ['Unexpected distributions',badge('Not assessed','warning'),
        'Validated reference distributions required'],
      ['Model input compatibility',badge('Not assessed','warning'),
        'Full preprocessing schema unavailable'],
      ['Original dataset comparison',badge('Not connected'),
        'Original indexed records required'],
      ['Identity / document checks',badge('Not implemented'),
        'No external verification service']
    ]))}

    ${panel('Record-level findings',
      issues.length?table(['Record','Issue','Action'],issues.map(([id,message])=>[
        esc(id),esc(message),button('Inspect','record:'+id,'tertiary compact')
      ])):empty('No issues found by implemented checks',
        'Passing these limited format checks does not verify the applicant or establish model compatibility.'))}`;
}

function validation() {
  return `
    ${header('Data Validation',
      'Inspect record quality and understand the limits of local data checks.',
      button('Run checks','validate','primary','shield'),'09 / Data integrity')}
    ${sourceNote()}
    ${notice('<strong>Scope limitation.</strong> This prototype does not verify identities, bank statements, credit bureau records or external documents. Matching a historical dataset record would not establish real-world authenticity.','warning')}
    <div class="stack" id="quality-results">${qualitySummary()}</div>
    ${panel('Research dataset reference',definitions([
      ['Home Credit file','<code>application_train.csv</code>'],
      ['Original shape','307,511 records · 122 columns'],
      ['Held-out demo','100 historical records · source file not loaded'],
      ['Reproducibility','Identical predictions reported across Colab and local Windows for all 100 records.'],
      ['Interpretation','Pipeline reproducibility does not establish real-world predictive validity.']
    ]))}`;
}

function governanceContent() {
  if(state.governanceTab==='performance')return `
    ${panel('Reported test results',performanceTable())}
    <div class="grid2">
      ${panel('Calibration',`
        ${definitions([
          ['Model A','Calibrated predictions'],
          ['Model C','Calibrated predictions'],
          ['Test Brier score','0.0680 for both models'],
          ['Calibration method','Not supplied'],
          ['Calibration curves','Not supplied']
        ])}`)}
      ${panel('Validation evidence',empty('Detailed validation results unavailable',
        'Separate validation-set metrics, model versions and tuning logs were not provided.'))}
    </div>
    ${notice('Model C has marginally lower ROC-AUC, slightly higher PR-AUC and accuracy, and lower recall. Consider these trade-offs alongside calibration and fairness rather than selecting on a single metric.')}`;

  if(state.governanceTab==='configuration')return `
    ${panel('Experimental model register',table(['Model','Configuration','Role'],[
      ['A','Original LightGBM baseline without gender or age as direct inputs.','Primary comparison'],
      ['B','Gender and age added as diagnostic inputs.','Diagnostic only; not recommended for deployment'],
      ['C','Employment-related inputs removed.','Primary comparison'],
      ['D','Identity-history features removed.','Experimental'],
      ['E','Income category removed.','Experimental']
    ]))}
    ${panel('Model C · removed features',`
      <div class="stack">
        ${['DAYS_EMPLOYED','FLAG_EMP_PHONE','ORGANIZATION_TYPE','OCCUPATION_TYPE']
          .map(f=>`<code>${f}</code>`).join('')}
      </div><hr>
      ${definitions([
        ['Model versions','Not supplied'],
        ['Hyperparameters','Not supplied'],
        ['Artifact availability','Not connected'],
        ['Inference environment','Offline frontend demonstration'],
        ['Deployment status','No deployment evidence supplied']
      ])}
    `)}`;

  if(state.governanceTab==='datasets')return `
    <div class="grid2">
      ${panel('Home Credit Default Risk',definitions([
        ['Role','Primary research dataset for Models A–E'],
        ['File','<code>application_train.csv</code>'],
        ['Size','307,511 historical applications'],
        ['Columns','122 original columns'],
        ['Non-default','282,686'],
        ['Default','24,825'],
        ['Population','Historical consumer credit applications']
      ]))}
      ${panel('UCI Default of Credit Card Clients',definitions([
        ['Role','Additional research baseline'],
        ['Size','30,000 records'],
        ['Inputs','23 original features'],
        ['Target','Next-month default'],
        ['Population','Historical Taiwanese credit-card clients']
      ]))}
    </div>
    ${panel('Held-out research demonstration',`
      <p>The research cohort contains 100 historical records, with 92 non-default and
      8 default evaluation outcomes. These are aggregate internal research counts.</p>
      <p class="muted">Evaluation labels are excluded from the individual prediction
      workflow. The supplied 100-record file is not embedded in this prototype.</p>
      ${notice('Reported identical outputs across Colab and Windows demonstrate
      inference reproducibility, not suitability for Indian MSME decisions.')}
    `)}`;

  return `
    <div class="grid2">
      ${panel('Gender disparities',comparisonChart(disparities.gender,12))}
      ${panel('Age disparities',comparisonChart(disparities.age,50))}
    </div>
    ${notice('Both experiments use the same reported threshold of 0.16.
      Model C reduces several observed gaps but does not improve every age metric.
      The comparison does not prove discrimination or guarantee fairness.','fairness')}
    ${button('Investigate in Fairness Monitor','go:fairness','secondary','arrow')}`;
}

function governance() {
  return `
    ${header('Model Governance',
      'Compare model design, measured performance, limitations and readiness for further research.',
      badge('Experimental models','warning'),'10 / Model oversight')}

    ${notice('<strong>Not validated for Indian MSME lending.</strong> No model in this research demonstration is presented as a production lending policy.','warning')}

    ${segmented([
      ['performance','Performance'],['configuration','Configuration'],
      ['datasets','Datasets'],['fairness','Fairness']
    ],state.governanceTab,'governance-tab')}

    <div class="stack">${governanceContent()}</div>

    ${panel('Deployment and oversight requirements',`
      <details><summary>Population and external validity</summary>
        Evaluate representative MSME data, business cash-flow conditions and
        the intended lending population before making deployment claims.</details>
      <details><summary>Model reliability</summary>
        Review calibration stability, drift, subgroup performance, sample sizes
        and uncertainty under the intended operating conditions.</details>
      <details><summary>Human oversight</summary>
        Establish authenticated reviewers, evidence handling, documented
        escalation and independent review of proposed corrections.</details>
      <details><summary>Technical traceability</summary>
        Version model artifacts, preprocessing, feature schemas, thresholds,
        explanations and immutable decision records separately.</details>
    `)}`;
}
"""

# ============================================================
# Local data import, navigation and interactions
# ============================================================

APP += r"""
const renderers={
  overview,explorer,assessment,explain,fairness,
  simulator,appeals,audit,validation,governance
};

function render(moveFocus=false) {
  const meta=pages.find(p=>p[0]===state.page)||pages[0];
  $('crumb').textContent=meta[1];
  document.title=meta[1]+' — FAIRLEND AI';
  renderNavigation();

  $('main').innerHTML=`<div class="page enter">${renderers[state.page]()}</div>
    <footer>FAIRLEND AI · Research demonstration ·
    Default-risk estimates are not lending decisions.</footer>`;

  if(moveFocus) {
    window.scrollTo({top:0,behavior:'instant'});
    $('main').focus({preventScroll:true});
  }
}

function go(page) {
  if(!Object.hasOwn(renderers,page))return;
  if($('modal').open)$('modal').close();
  if(document.body.classList.contains('drawer'))drawer(false);
  state.page=page;
  if(location.hash!=='#'+page)history.pushState({page},'','#'+page);
  render(true);
}

function selectRecord(id,page='assessment') {
  if(!records.some(r=>r.id===id))return;
  state.selected=id;
  state.scenario=null;
  go(page);
}

function resetFilters() {
  Object.assign(state,{
    q:'',loan:'',risk:'',status:'',pageNo:1,sort:'id',dir:1
  });
}

function refreshDirectory() {
  $('directory-results').innerHTML=explorerResults();
}

function importModal() {
  modal('Import applicant records',`
    <form id="import-form">
      <p class="small muted">Choose a JSON array exported from your research pipeline.
      Import replaces the active applicant collection. Nothing is uploaded.
      Do not include personal identifiers, protected attributes or evaluation labels.</p>
      <label class="field"><span>JSON file · maximum 5 MB</span>
        <input type="file" name="file" accept=".json,application/json" required></label>
      <details><summary>Accepted record schema</summary>
        <pre>${esc(JSON.stringify([{
          id:'RECORD-ID',
          loanType:'Cash loans',
          income:null,credit:null,annuity:null,
          riskA:null,riskC:null,
          versionA:null,versionC:null,
          predictedAt:null,
          shapA:[],shapC:[]
        }],null,2))}</pre>
        <p class="small">Use numeric financial fields. Probabilities must be between
        0 and 1, or null. SHAP arrays accept objects with a feature string and numeric
        value. The importer does not calculate or authenticate these values.</p>
      </details>
      <div id="import-error" role="alert"></div>
      ${notice('Current imported records and their in-memory review history will be replaced. Export review events first if you need to retain them.','warning')}
      <div class="actions">
        <button class="btn primary">Load local JSON</button>
        ${button('Cancel','close')}
        ${source!=='fixtures'?button('Restore UI fixtures','restore','tertiary'):''}
      </div>
    </form>`);
}

function validateImport(data) {
  if(!Array.isArray(data)||data.length<1||data.length>1000)
    throw Error('Provide an array containing between 1 and 1,000 records.');

  const seen=new Set();
  const allowed=new Set([
    'id','loanType','income','credit','annuity','riskA','riskC',
    'versionA','versionC','predictedAt','shapA','shapC'
  ]);

  return data.map((x,i)=>{
    const row='Record '+(i+1)+': ';
    if(!x||Array.isArray(x)||typeof x!=='object')throw Error(row+'Invalid record.');
    if(Object.keys(x).some(k=>!allowed.has(k)))
      throw Error(row+'Unexpected field. Remove labels, demographics and unsupported fields.');
    if(typeof x.id!=='string'||!/^[A-Za-z0-9_-]{1,64}$/.test(x.id))
      throw Error(row+'ID must use letters, digits, underscores or hyphens.');
    if(seen.has(x.id))throw Error(row+'Duplicate applicant ID.');
    seen.add(x.id);

    const r={
      id:x.id,loanType:x.loanType??'',
      income:x.income??null,credit:x.credit??null,annuity:x.annuity??null,
      riskA:x.riskA??null,riskC:x.riskC??null,
      versionA:x.versionA??null,versionC:x.versionC??null,
      predictedAt:x.predictedAt??null,
      shapA:x.shapA??null,shapC:x.shapC??null
    };

    if(typeof r.loanType!=='string'||r.loanType.length>100)
      throw Error(row+'Invalid loan type.');

    for(const k of ['income','credit','annuity']) {
      if(r[k]!=null&&!Number.isFinite(r[k]))throw Error(row+k+' must be numeric or null.');
    }

    for(const k of ['riskA','riskC']) {
      if(r[k]!=null&&(!Number.isFinite(r[k])||r[k]<0||r[k]>1))
        throw Error(row+k+' must be a probability from 0 to 1.');
    }

    for(const k of ['versionA','versionC','predictedAt']) {
      if(r[k]!=null&&(typeof r[k]!=='string'||r[k].length>120))
        throw Error(row+'Invalid metadata field '+k+'.');
    }

    for(const k of ['shapA','shapC']) {
      if(r[k]==null)continue;
      if(!Array.isArray(r[k])||r[k].length>300||
        r[k].some(t=>!t||typeof t.feature!=='string'||
          !t.feature.trim()||t.feature.length>120||!Number.isFinite(t.value)))
        throw Error(row+'Malformed SHAP contribution.');
      r[k]=r[k].map(t=>({feature:t.feature,value:t.value}));
    }
    return r;
  });
}

async function loadJSON(form) {
  const file=form.elements.file.files[0];
  const submit=form.querySelector('[type="submit"]')||form.querySelector('button:not([type])');
  const error=$('import-error');
  try {
    if(!file||file.size>5*1024*1024)throw Error('Choose a JSON file smaller than 5 MB.');
    submit.disabled=true;
    submit.textContent='Reading…';
    error.innerHTML='<div class="skeleton" aria-label="Reading local file"></div>';

    const parsed=JSON.parse(await file.text());
    const imported=validateImport(parsed);
    if(!$('modal').open||!form.isConnected)return;

    records=imported;
    source='import';
    events=[];
    state.selected=records[0].id;
    state.scenario=null;
    resetFilters();
    appendEvent({
      kind:'Import',id:'COLLECTION',
      message:records.length+' local applicant records imported.'
    });
    $('modal').close();
    go('explorer');
    notify(records.length+' local records loaded.');
  } catch(err) {
    error.innerHTML=notice(esc(err instanceof SyntaxError?
      'The selected file is not valid JSON.':err.message),'error');
  } finally {
    submit.disabled=false;
    submit.textContent='Load local JSON';
  }
}

function saveReview(form,isNew) {
  const values=Object.fromEntries(new FormData(form));
  for(const key in values)values[key]=String(values[key]).trim();

  if(isNew&&values.explanation.length<10) {
    form.elements.explanation.setCustomValidity('Enter at least 10 non-space characters.');
    form.elements.explanation.reportValidity();return;
  }

  if(!isNew) {
    if(values.reviewer.length<2||values.notes.length<5) {
      notify('Enter a reviewer and meaningful review notes.');
      const input=values.reviewer.length<2?form.elements.reviewer:form.elements.notes;
      input.setCustomValidity('Please enter a meaningful value.');
      input.reportValidity();return;
    }
    if(values.status==='Resolved'&&!values.resolution) {
      form.elements.resolution.setCustomValidity('Describe the resolution.');
      form.elements.resolution.reportValidity();return;
    }
  }

  const r=selected(),previous=latest(r.id);
  const entry=isNew?
    {kind:'Review',id:r.id,status:'Submitted',...values}:
    {kind:'Review',id:r.id,field:previous.field,
      explanation:previous.explanation,...values};

  const persisted=appendEvent(entry);
  $('modal').close();
  render();
  notify(persisted?'Review event recorded locally.':
    'Recorded in memory only. Browser storage is unavailable.');
}

function actionHandler(action) {
  if(commonAction(action))return;
  const [cmd,arg]=action.split(':');

  switch(cmd) {
    case 'go':go(arg);break;
    case 'record':selectRecord(arg);break;
    case 'review-record':selectRecord(arg,'appeals');break;
    case 'drawer-open':drawer(true);break;
    case 'drawer-close':drawer(false);break;
    case 'collapse':
      document.body.classList.toggle('collapsed');
      storage.write('collapsed',document.body.classList.contains('collapsed'));
      break;
    case 'import':importModal();break;
    case 'restore':
      records=makeFixtures();
      source='fixtures';
      events=storage.read('fixture-events',[]);
      if(!Array.isArray(events))events=[];
      state.selected=records[0].id;
      state.scenario=null;
      resetFilters();
      $('modal').close();
      go('explorer');
      notify('Synthetic interface records restored.');
      break;
    case 'sort':
      state.dir=state.sort===arg?-state.dir:1;
      state.sort=arg;
      state.pageNo=1;
      refreshDirectory();
      break;
    case 'prev':state.pageNo--;refreshDirectory();break;
    case 'next':state.pageNo++;refreshDirectory();break;
    case 'reset-filter':resetFilters();render();break;
    case 'explanation':state.explanation=arg;render();break;
    case 'fair-group':state.fairGroup=arg;render();break;
    case 'threshold-reset':state.threshold=.16;render();break;
    case 'scenario-reset':state.scenario=null;render();break;
    case 'appeal-new':appealModal();break;
    case 'review-edit':reviewModal();break;
    case 'review-escalate':reviewModal(true);break;
    case 'event':inspectEvent(Number(arg));break;
    case 'audit-reset':
      Object.assign(state,{auditSearch:'',auditType:'',auditDate:''});
      render();break;
    case 'export':
      download('fairlend-audit.json',JSON.stringify({
        exportedAt:new Date().toISOString(),
        scope:'Local prototype events only',
        events:filteredEvents()
      },null,2));
      notify('Filtered audit export prepared.');
      break;
    case 'validate':
      $('quality-results').innerHTML=qualitySummary();
      notify('Local quality checks completed.');
      break;
    case 'governance-tab':
      state.governanceTab=arg;
      render();break;
  }
}

document.addEventListener('click',e=>{
  const t=e.target.closest('[data-action]');
  if(t&&!t.disabled)actionHandler(t.dataset.action);
});

document.addEventListener('input',e=>{
  const el=e.target;
  if(el.setCustomValidity)el.setCustomValidity('');

  if(el.id==='record-search') {
    state.q=el.value;
    state.pageNo=1;
    refreshDirectory();
  }
  if(el.id==='threshold') {
    state.threshold=Number(el.value);
    $('threshold-output').textContent=state.threshold.toFixed(2);
    $('fairness-results').innerHTML=fairnessResults();
  }
  if(el.id==='audit-search') {
    state.auditSearch=el.value;
    $('audit-results').innerHTML=auditResults();
  }
});

document.addEventListener('change',e=>{
  const t=e.target;
  if(t.id==='active-record') {
    state.selected=t.value;
    state.scenario=null;
    render();
    $('active-record').focus();
  }
  if(t.closest('#directory-filters')&&['loan','risk','status'].includes(t.name)) {
    state[t.name]=t.value;
    state.pageNo=1;
    refreshDirectory();
  }
  if(t.id==='review-filter') {
    state.reviewFilter=t.value;render();
  }
  if(t.id==='audit-type'||t.id==='audit-date') {
    if(t.id==='audit-type')state.auditType=t.value;
    else state.auditDate=t.value;
    $('audit-results').innerHTML=auditResults();
  }
  if(t.name==='status'&&t.form?.id==='review-form')
    t.form.elements.resolution.setCustomValidity('');
});

document.addEventListener('submit',e=>{
  e.preventDefault();
  const form=e.target;
  if(form.id==='import-form')loadJSON(form);
  if(form.id==='appeal-form')saveReview(form,true);
  if(form.id==='review-form')saveReview(form,false);
  if(form.id==='scenario-form') {
    const values=Object.fromEntries(new FormData(form));
    state.scenario={
      id:state.selected,
      income:Number(values.income),
      credit:Number(values.credit),
      annuity:Number(values.annuity)
    };
    $('scenario-preview').innerHTML=scenarioPreview();
    notify('Financial inputs compared. No prediction generated.');
  }
});

document.addEventListener('keydown',e=>{
  if(e.key==='Escape'&&document.body.classList.contains('drawer'))drawer(false);

  if(e.key==='Tab'&&document.body.classList.contains('drawer')) {
    const controls=[...$('sidebar').querySelectorAll('button:not(:disabled)')]
      .filter(x=>x.getClientRects().length);
    if(!controls.length)return;
    const first=controls[0],last=controls[controls.length-1];
    if(e.shiftKey&&document.activeElement===first) {
      e.preventDefault();last.focus();
    } else if(!e.shiftKey&&document.activeElement===last) {
      e.preventDefault();first.focus();
    }
  }
});

window.addEventListener('resize',syncDrawer);
window.addEventListener('popstate',()=>{
  const key=location.hash.slice(1);
  state.page=Object.hasOwn(renderers,key)?key:'overview';
  render(true);
});

shell();

const initial=location.hash.slice(1);
if(Object.hasOwn(renderers,initial))state.page=initial;

render();
"""

# ============================================================
# Write both complete standalone HTML files
# ============================================================

def document(title, script):
    return f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="FAIRLEND AI research demonstration">
  <title>{title}</title>
  <style id="shared-css">
{CSS}
  </style>
  <script>
    try {{
      document.documentElement.dataset.theme =
        JSON.parse(localStorage.getItem('fairlend.theme')) === 'dark'
          ? 'dark' : 'light';
    }} catch {{}}
  </script>
</head>
<body>
  <div id="root">
    <div style="max-width:800px;margin:90px auto;padding:24px">
      <div class="skeleton" style="height:36px;width:55%"></div>
      <div class="skeleton mt"></div>
      <div class="skeleton mt" style="width:80%"></div>
      <noscript>Enable JavaScript to use the FAIRLEND prototype.</noscript>
    </div>
  </div>
  <dialog id="modal" aria-labelledby="modal-title"></dialog>
  <div id="toast" class="toast" role="status" aria-live="polite" hidden></div>
  <div id="tooltip" role="tooltip" hidden></div>
  <script>
{COMMON}
{script}
  </script>
</body>
</html>
"""

files = {
    "fairlend-style-guide.html": document(
        "FAIRLEND AI — Design System", GUIDE
    ),
    "fairlend-prototype.html": document(
        "FAIRLEND AI — Executive Overview", APP
    ),
}

for filename, content in files.items():
    path = Path(filename)
    path.write_text(content, encoding="utf-8")
    print(f"Created: {path.resolve()} ({path.stat().st_size:,} bytes)")

print()
print("FAIRLEND AI — HTML generation finished.")
print("Open fairlend-prototype.html in a browser.")
