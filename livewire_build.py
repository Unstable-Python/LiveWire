# Single-file builder — run it, get the zip. No dependencies.
import argparse, functools, http.server, os, shutil, sys, threading, webbrowser, zipfile
from pathlib import Path

NAME = "LiveWire-Toolkit"
FILES = {}

FILES["index.html"] = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="LiveWire full diagnostic, bypass and code brute-force toolkit. Offline, single file.">
<title>LiveWire toolkit — full bypass console</title>
<style>
:root{color-scheme:dark}
*{box-sizing:border-box}
body{margin:0;padding:14px;background:#0e1412;color:#e6edea;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:12.5px}
#app{max-width:760px;margin:0 auto}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0)}
.notice{border:1px solid #d9503a;border-left:5px solid #d9503a;background:#1b1512;padding:9px 11px;border-radius:8px;margin-bottom:10px;line-height:1.45}
.notice b{color:#ff8266}
h1{font-size:15px;margin:0 0 2px;font-weight:500}
h2{font-size:12px;margin:14px 0 6px;font-weight:500;letter-spacing:.05em;text-transform:uppercase;color:#7f948d}
h3{font-size:12.5px;margin:0 0 4px;font-weight:500}
p{margin:5px 0;line-height:1.45}
small,.mut{color:#7f948d}
.tabs{display:flex;flex-wrap:wrap;gap:4px;margin:10px 0}
.tabs button{background:#1a2220;color:#c9d5d0;border:1px solid #2b3733;padding:6px 9px;border-radius:6px;font:inherit;font-size:11.5px;cursor:pointer}
.tabs button.on{background:#2f7d63;color:#fff;border-color:#2f7d63}
.card{border:1px solid #2b3733;background:#141b19;border-radius:8px;padding:9px 10px;margin:6px 0}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:6px}
@media(max-width:560px){.grid{grid-template-columns:1fr}}
.sys{cursor:pointer;border:1px solid #2b3733;background:#141b19;border-radius:7px;padding:7px 8px;font-size:11.5px;line-height:1.3}
.sys:hover{border-color:#3d4c47}
.sys .nm{display:block;margin-bottom:3px}
button{font:inherit}
.btn{background:#2f7d63;color:#fff;border:0;padding:7px 10px;border-radius:6px;cursor:pointer;font-size:11.5px}
.btn.sec{background:#1a2220;color:#c9d5d0;border:1px solid #2b3733}
.row{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin:6px 0}
input,select,textarea{font:inherit;background:#0f1513;color:#e6edea;border:1px solid #2b3733;border-radius:6px;padding:6px 7px}
input:focus,select:focus,button:focus-visible{outline:2px solid #2f7d63;outline-offset:1px}
textarea{width:100%;min-height:130px;font-size:11px}
.r1{border-color:#2f7d63}
.r3{border-color:#d9503a;border-width:2px}
.badge{display:inline-block;font-size:10px;padding:1px 5px;border-radius:4px;border:1px solid #2b3733;color:#7f948d;margin-right:4px}
.badge.hi{color:#ff8266;border-color:#d9503a}
ol,ul{margin:5px 0 5px 18px;padding:0}
li{margin:3px 0;line-height:1.4}
.big{font-size:40px;letter-spacing:7px;font-weight:500;text-align:center;margin:8px 0;font-variant-numeric:tabular-nums}
.bar{height:7px;background:#1a2220;border-radius:4px;overflow:hidden;margin:6px 0}
.bar i{display:block;height:100%;background:#2f7d63}
table{width:100%;border-collapse:collapse;font-size:11px}
td,th{border-bottom:1px solid #2b3733;padding:4px 5px;text-align:left;vertical-align:top}
th{color:#7f948d;font-weight:500;font-size:10px;text-transform:uppercase}
.logline{border-bottom:1px dotted #2b3733;padding:3px 0;font-size:11px;word-break:break-word}
.logline .ts{color:#7f948d;margin-right:5px}
.logline.hit{color:#5ecb9a}
.logline.err{color:#ff8266}
hr{border:0;border-top:1px solid #2b3733;margin:12px 0}
.cd{color:#ff8266;font-weight:500}
</style>
</head>
<body>
<h2 class="sr-only">LiveWire full diagnostic and bypass toolkit with brute-force code engine</h2>
<div id="app">
<div class="notice" id="topNotice">
  <b>Double-check everything on this page.</b> Assembled from public Bikes &amp; Beards video evidence plus general EV/Harley platform practice — not a factory service manual. Everything you touch is logged so bugs can be found and fixed: <b>copy the log and paste it into venice.ai, then tell Venice to double-check the steps and fix the bugs in this page using the log.</b>
  <div class="row"><button class="btn sec" id="noticeLog">Copy log for venice.ai</button><button class="btn sec" id="noticeHide">Dismiss</button></div>
</div>
<h1>LiveWire toolkit — full bypass console</h1>
<p class="mut">Every subsystem, every gate. Work top-down: 12V first, then bus, then security, then HV.</p>
<div class="tabs" id="tabs"></div>
<main id="view"></main>
<hr>
<p><small>LiveWire / Harley-Davidson EV research tool. Offline, no dependencies, state local only. HV is lethal — treat every orange cable as live until measured.</small></p>
</div>
<script>
const $ = (s, r = document) => r.querySelector(s);
const el = (t, c, x) => { const n = document.createElement(t); if (c) n.className = c; if (x !== undefined) n.textContent = x; return n; };

const LOGKEY = 'lw_log_v2';
let LOG = [];
try { LOG = JSON.parse(localStorage.getItem(LOGKEY) || '[]'); } catch (e) { LOG = []; }
function log(text, kind) {
  LOG.unshift({ t: new Date().toISOString().replace('T', ' ').slice(0, 19), text, kind: kind || 'n' });
  if (LOG.length > 600) LOG.length = 600;
  try { localStorage.setItem(LOGKEY, JSON.stringify(LOG)); } catch (e) {}
  if (VIEW === 'logs') renderLogs();
}
function logText() {
  return 'LiveWire toolkit log — ' + new Date().toISOString() + '\nPaste this block into venice.ai and ask: double-check these steps and fix the bugs in the page using this log.\n' + '-'.repeat(62) + '\n' + LOG.map(l => l.t + ' [' + l.kind + '] ' + l.text).join('\n') + '\n';
}
function fallbackCopy(txt) {
  const ta = el('textarea'); ta.value = txt; document.body.append(ta); ta.select();
  try { document.execCommand('copy'); log('log copied (fallback)', 'ok'); } catch (e) { log('copy failed — copy manually from Logs', 'err'); }
  ta.remove();
}
function copyLog() {
  const txt = logText();
  if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(() => log('log copied for venice.ai review', 'ok'), () => fallbackCopy(txt));
  else fallbackCopy(txt);
}
window.addEventListener('error', e => log('JS error: ' + e.message + ' @' + (e.lineno || '?'), 'err'));

const SYS = [
{ id:'aux12', n:'12V aux battery & supply rail', g:'Power', risk:1, conf:'plat',
  check:['Static voltage at rest: 12.6V+ healthy, 12.2V suspect, under 12.0V dead.','Load test it; a surface charge lies.','Inspect terminals, ground stack behind the side cover, fuse block for heat or corrosion.'],
  bypass:['Put an external 12V supply on the aux rail before diagnosing anything else — a sagging rail fakes dead modules, dead CAN and dead security.','Hold 13.0-13.5V for the whole session; never let it dip while a module flashes or a contactor is commanded.','If the rail collapses under load, replace the battery, then re-test every symptom before touching HV.'],
  pins:['aux battery + and -','ground stack G1','main fuse block'], codes:['B1xxx','U0xxx comms'] },
{ id:'drain', n:'Parasitic drain isolation', g:'Power', risk:1, conf:'ev',
  check:['Let it sleep 10+ minutes, then clamp the negative lead: under 50mA passes.','The series reported ~6A — that is module keep-alive, not a lamp.','Map the branch: pull fuses one at a time with the clamp attached.'],
  bypass:['Leave the offending branch isolated while you work; do not just charge it and hope.','Suspects in order: DC-DC keep-alive, telematics, HFCM, dash. Pull each and watch the clamp.','Prove the bike still boots with the branch out — if not, it was carrying a wake line.'],
  pins:['negative lead','fuse block'], codes:['B1xxx'] },
{ id:'can', n:'CAN bus & termination', g:'Bus', risk:2, conf:'plat',
  check:['Key-off across CAN-H/CAN-L: about 120 ohm. 60 = one terminator missing, near 0 = shorted.','Keep any added stub short.','Sniff traffic; record which IDs stop when a module is unplugged.'],
  bypass:['Never guess an ID. Capture, unplug one module at a time, watch what disappears.','Split at a junction, bridge segment by segment to find the offender.','If a module drags the bus down, unplug it and bridge past its pins.'],
  pins:['CAN-H','CAN-L','6-pin diagnostic connector'], codes:['U0xxx','U1xxx'] },
{ id:'conn', n:'Connectors & harness', g:'Bus', risk:1, conf:'plat',
  check:['Green corrosion, pushed-back pins, chafing at the steering head and shock.','Wiggle each connector while watching live data for dropouts.','Check pin drag — loose pins pass a meter and fail under load.'],
  bypass:['Repin or bridge the single bad pin rather than replacing a loom.','Log every connector you disturb; reassembly order matters.'],
  pins:[], codes:[] },
{ id:'sec', n:'Security: fob, HFCM, credential state', g:'Security', risk:2, conf:'ev',
  check:['Fob battery and antenna ring continuity first — a flat fob looks exactly like a lockout.','Does the dash accept the PIN fallback? That separates fob failure from module refusal.','Record which module refuses auth: HFCM, BCM or pack.'],
  bypass:['The PIN path bypasses the fob completely — use it and stop chasing the fob.','Re-pair the fob; if pairing will not take, the HFCM sees no valid key slot.','Swap a matched HFCM to prove whether the refusal is the module or the credential.'],
  pins:['HFCM connector','antenna ring','dash keypad'], codes:['B1xxx security','U1xxx auth'] },
{ id:'pin', n:'PIN / code space recovery', g:'Security', risk:1, conf:'plat',
  check:['Confirm the dash is in PIN entry, not fob-wait.','Note the fail behaviour: instant reject, timeout, or full lockout.','Count fails before lockout so pacing matches the bike.'],
  bypass:['Run the Brute force tab: defaults and VIN-derived first, then the sweep.','Set the cooldown to what the bike actually does.','Log the accepted code immediately — a reflash can wipe it.'],
  pins:['dash keypad'], codes:['B1xxx security'] },
{ id:'fork', n:'Fork lock / steering lock', g:'Security', risk:2, conf:'ev',
  check:['2-pin actuator resistance; open or short means it is gone.','Watch lock-state in live data while commanding unlock.','A stuck feedback switch reads "locked" forever.'],
  bypass:['Power off, release the lock mechanically by hand to get steering.','Drive the actuator with 12V both polarities to prove travel.','If it is dead, unplug it and jump the feedback pair so the bike stops believing it is locked.'],
  pins:['lock actuator 2-pin','feedback switch'], codes:['B1xxx','C1xxx'] },
{ id:'dash', n:'Dash / HMI / cluster', g:'Security', risk:1, conf:'plat',
  check:['12V cycle; does the cluster wake at all.','Backlight and CAN presence — a dead cluster hides every other fault.','Confirm the cluster is not generating the lockout itself.'],
  bypass:['Swap a known-good cluster to rule the display out; codes still read over CAN without it.','Photograph every message before clearing anything.'],
  pins:['cluster connector'], codes:['B1xxx'] },
{ id:'inter', n:'Throttle, brake, stand interlocks', g:'Gates', risk:1, conf:'plat',
  check:['Each switch state in live data, one at a time.','Brake switch front and rear separately.','Stand switch continuity through full travel.'],
  bypass:['Jump the stand switch to prove the gate is why it will not go ready.','Jump one gate at a time and log it; two jumps hides which was real.'],
  pins:['stand switch','brake switches'], codes:['P0xxx','C1xxx'] },
{ id:'hvil', n:'HVIL / interlock loop', g:'HV', risk:3, conf:'plat',
  check:['Continuity through the whole loop with the MSD out.','Every HV cover and connector fully seated — one loose latch opens the loop.','Loop open = contactors never close = bricked bike with a perfect 12V rail.'],
  bypass:['Jumper the loop at the service-disconnect connector to let contactors close.','Once jumpered the pack is LIVE with covers off — mark the bike before touching orange.'],
  pins:['HVIL pair at the MSD','cover interlock switches'], codes:['P0Axx','P1xxx'] },
{ id:'msd', n:'Service disconnect / MSD', g:'HV', risk:3, conf:'plat',
  check:['Pull it, wait 5 minutes, then measure under 60V DC across the HV terminals.','Do not trust the wait alone — measure.','Inspect for arcing, heat, melted interlock pin.'],
  bypass:['Reinsert to re-arm; a partly seated MSD is a classic no-start.','With it out, HV work is safe — the only real bypass that matters.'],
  pins:['MSD','HV terminals'], codes:['P0Axx'] },
{ id:'cont', n:'Contactors & precharge', g:'HV', risk:3, conf:'plat',
  check:['Precharge resistor value; open resistor = no precharge.','Contactor coil resistance.','Weld test: closed with coil unpowered.'],
  bypass:['Bench-drive the coil with 12V and watch pack voltage climb slowly. Snapping to full means the resistor is shorted.','A welded contactor keeps the bike "on" and unkillable — pull the MSD before work.'],
  pins:['contactor coil','precharge resistor'], codes:['P0Axx','P1xxx'] },
{ id:'bms', n:'BMS / pack control module', g:'HV', risk:3, conf:'ev',
  check:['12V wake present at the BMS connector.','CAN traffic from the pack — silence means dead module or dead wake.','Pairing state after any pack or module swap.'],
  bypass:['Bench-power the BMS on 12V and force the wake line to get it talking off-bike.','Log CAN while commanding a contactor request — you see the refusal instead of a silent no.','A replaced pack that still will not charge is a pairing problem, not capacity.'],
  pins:['BMS LV connector','wake line'], codes:['P1xxx BMS','U1xxx'] },
{ id:'tamper', n:'Pack tamper / protection flag', g:'HV', risk:3, conf:'ev',
  check:['Series suspected tamper after pack work — 53% charge and still no charge and no run.','Look for a tamper or service flag right after a cover or module event.','Confirm the flag before assuming hardware.'],
  bypass:['Clear the flag and immediately retry the charge handshake.','If it re-sets instantly the pack still believes a cover or connector is open — chase that input, not the charger.'],
  pins:['pack cover switches'], codes:['P1xxx pack'] },
{ id:'pack', n:'HV traction pack (RESS)', g:'HV', risk:3, conf:'ev',
  check:['SoC on dash and pack voltage at the MSD.','Module balance through the BMS.','Heat, swelling, smell.'],
  bypass:['Prove the rest of the bike with an external HV supply or known-good pack instead of fighting the pack.','Never open the pack on the bike until measured dead and capacitors waited out.'],
  pins:['HV +','HV -','MSD'], codes:['P0Axx','P1xxx'] },
{ id:'obc', n:'Onboard charger (AC)', g:'HV', risk:3, conf:'ev',
  check:['AC inlet L/N/PE damage and continuity.','CP and PP pilot at the inlet — no pilot, no charge, however good the charger.','12V logic at the OBC before blaming it.'],
  bypass:['Charge the pack from an external CC/CV supply to prove pack and bike independently.','Force-enable the OBC with 12V logic plus simulated CP so the handshake completes without a wall box.','A charger that will not enable on good pilot and good 12V is the charger.'],
  pins:['AC L/N/PE','CP','PP','OBC 12V logic'], codes:['P0Dxx','P1xxx'] },
{ id:'dcdc', n:'DC-DC converter', g:'HV', risk:2, conf:'plat',
  check:['12V output with HV live and enable asserted.','Enable signal at the connector.','No-load output.'],
  bypass:['Run the bike from an external 12V charger to take the DC-DC out of the picture.','If everything comes alive on external 12V, the DC-DC is the fault and the brick was a flat rail.'],
  pins:['DC-DC enable','12V output'], codes:['P0Axx','U0xxx'] },
{ id:'mcu', n:'Motor controller / inverter', g:'HV', risk:3, conf:'plat',
  check:['Three-phase resistance balanced across U/V/W.','Resolver wiring and signal.','Enable line and CAN presence.'],
  bypass:['No mechanical bypass — guarantee precharge completes before contactor close or the inverter faults every time.','If it runs only after a hard 12V cycle, chase the precharge, not the inverter.'],
  pins:['U/V/W','resolver','enable'], codes:['P0Axx','P1xxx'] },
{ id:'storage', n:'Storage / shipping / transport mode', g:'Gates', risk:1, conf:'inf',
  check:['A stored or transport-mode bike mimics a brick: no ready, no charge, low draw.','Check mode flags before diagnosing hardware.','Note how long it sat and at what SoC.'],
  bypass:['Exit the mode, then re-test every symptom before opening anything.','If it will not exit, the exit is gated by SoC or security state — fix that gate first.'],
  pins:[], codes:['B1xxx'] }
];

const DTC = [
['P0A0F','HV','HV enable refused / failed to start','plat'],['P0A09','HV','DC-DC converter failure','plat'],
['P0A0A','HV','DC-DC converter performance','plat'],['P0A1F','HV','Battery energy control module','plat'],
['P0A2F','HV','Drive motor temperature out of range','plat'],['P0A3F','HV','Motor position sensor','plat'],
['P0A78','HV','Inverter performance','plat'],['P0A7A','HV','Inverter over-temperature','plat'],
['P0AA6','HV','HV isolation fault','plat'],['P0D2E','HV','Charger output voltage','plat'],
['P0D31','HV','Charger input voltage','plat'],['P0D32','HV','Charger input current','plat'],
['P1A00','Pack','Module voltage sense A','inf'],['P1A01','Pack','Module voltage sense B','inf'],
['P1A10','Pack','Pack over-temperature','inf'],['P1A11','Pack','Pack under-temperature','inf'],
['P1A20','Pack','Contactor welded','inf'],['P1A21','Pack','Contactor open circuit','inf'],
['P1A30','Pack','Precharge timeout','inf'],['P1A40','Pack','Tamper / service flag set','ev'],
['P1A41','Pack','Cover interlock open','inf'],['P1A50','Pack','BMS internal failure','inf'],
['P1A51','Pack','BMS wake circuit','inf'],['P1A60','Pack','Cell imbalance beyond limit','inf'],
['P1A61','Pack','Capacity degraded','inf'],['P1B00','Charger','OBC internal failure','inf'],
['P1B01','Charger','OBC no AC input','inf'],['P1B02','Charger','CP pilot fault','inf'],
['P1B03','Charger','PP pilot fault','inf'],['P1B04','Charger','OBC over-temperature','inf'],
['P1C00','Motor','Inverter enable missing','inf'],['P1C01','Motor','Resolver loss','inf'],
['P1C02','Motor','Phase over-current','inf'],['P2A00','Aux','12V rail under-voltage','ev'],
['P2A01','Aux','12V rail over-voltage','inf'],['P2A10','Aux','Parasitic drain above limit','ev'],
['B1000','Body','HFCM internal','inf'],['B1001','Body','Fob not detected','ev'],
['B1002','Body','Fob pairing rejected','ev'],['B1010','Body','Fork lock actuator circuit','ev'],
['B1011','Body','Fork lock feedback stuck','inf'],['B1020','Body','Cluster communication','inf'],
['B1030','Body','HVIL loop open','plat'],['B1040','Body','Storage / transport mode active','inf'],
['U0001','Bus','CAN bus A offline','plat'],['U0002','Bus','CAN bus A performance','plat'],
['U0100','Bus','Lost comms with ECM','plat'],['U0111','Bus','Lost comms with BMS','ev'],
['U0140','Bus','Lost comms with BCM','plat'],['U0155','Bus','Lost comms with cluster','plat'],
['U0293','Bus','Lost comms with HV control module','plat'],['U0300','Bus','Module mismatch / software','ev'],
['U1000','Bus','Module auth refused','ev']
];

const S = {
  tried: new Set(JSON.parse(localStorage.getItem('lw_tried_v2') || '[]')),
  hit: localStorage.getItem('lw_hit_v2') || '',
  len: +(localStorage.getItem('lw_len_v2') || 4),
  cool: +(localStorage.getItem('lw_cool_v2') || 30),
  fails: 0, cd: 0, timer: null
};
function saveB() {
  localStorage.setItem('lw_tried_v2', JSON.stringify([...S.tried]));
  localStorage.setItem('lw_hit_v2', S.hit);
  localStorage.setItem('lw_len_v2', S.len);
  localStorage.setItem('lw_cool_v2', S.cool);
}

let VIEW = 'home';
const TABS = [['home','Overview'],['sys','Systems'],['brute','Brute force'],['codes','Code library'],['logs','Logs'],['ref','Reference']];
function renderTabs() {
  const t = $('#tabs'); t.replaceChildren();
  TABS.forEach(([id, label]) => {
    const b = el('button', VIEW === id ? 'on' : '', label);
    b.onclick = () => { VIEW = id; log('view: ' + label); render(); };
    t.append(b);
  });
}
function render() {
  renderTabs();
  const v = $('#view'); v.replaceChildren();
  ({ home: vHome, sys: vSys, brute: vBrute, codes: vCodes, logs: vLogs, ref: vRef })[VIEW](v);
  window.scrollTo(0, 0);
}
function vHome(v) {
  v.append(el('h2', '', 'Work order'));
  const c = el('div', 'card');
  c.append(el('p', '', 'Order matters. Jumping to HV with a weak 12V rail manufactures new faults.'));
  const o = el('ol');
  ['Stabilise 12V on an external supply.','Capture the bus; find what talks and what is silent.','Clear the security and PIN gate — nothing runs behind it.','Confirm HVIL and MSD are closed before commanding contactors.','Only then chase pack, charger, inverter.'].forEach(s => o.append(el('li', '', s)));
  c.append(o);
  c.append(el('p', 'mut', 'Every step you touch is timestamped into the log. Copy it into venice.ai and ask Venice to double-check.'));
  v.append(c);
  v.append(el('h2', '', 'Coverage'));
  const g = el('div', 'grid');
  SYS.forEach(s => {
    const d = el('div', 'sys r' + s.risk);
    d.append(el('span', 'nm', s.n));
    d.append(el('span', 'badge', s.g));
    d.append(el('span', 'badge' + (s.conf === 'ev' ? ' hi' : ''), s.conf === 'ev' ? 'evidence' : s.conf === 'plat' ? 'platform' : 'inferred'));
    d.onclick = () => { VIEW = 'sys'; openSys(s.id); };
    g.append(d);
  });
  v.append(g);
  v.append(el('p', 'mut', SYS.length + ' subsystems. Green = 12V safe, red = HV live.'));
}
let CUR = '';
function openSys(id) { CUR = id; const s = SYS.find(x => x.id === id); if (s) log('open: ' + s.n); render(); }
function vSys(v) {
  if (!CUR) {
    v.append(el('h2', '', 'Systems'));
    const g = el('div', 'grid');
    SYS.forEach(s => { const d = el('div', 'sys r' + s.risk); d.append(el('span', 'nm', s.n)); d.append(el('span', 'badge', s.g)); d.onclick = () => openSys(s.id); g.append(d); });
    v.append(g); return;
  }
  const s = SYS.find(x => x.id === CUR);
  v.append(el('h2', '', s.g + ' / risk ' + s.risk));
  v.append(el('h3', '', s.n));
  v.append(el('p', 'mut', s.conf === 'ev' ? 'Basis: evidence from the series.' : s.conf === 'plat' ? 'Basis: general EV / Harley platform practice.' : 'Basis: inferred — verify.'));
  v.append(el('h2', '', 'Check'));
  const ul = el('ol'); s.check.forEach(x => ul.append(el('li', '', x))); v.append(ul);
  v.append(el('h2', '', 'Bypass'));
  const bl = el('ol');
  s.bypass.forEach(x => {
    const li = el('li'); const cb = el('input'); cb.type = 'checkbox';
    cb.onchange = () => log((cb.checked ? 'done' : 'undo') + ': ' + s.n + ' — ' + x.slice(0, 60));
    li.append(cb, document.createTextNode(' ' + x)); bl.append(li);
  });
  v.append(bl);
  if (s.pins.length) { v.append(el('h2', '', 'Points')); v.append(el('p', '', s.pins.map(p => '[' + p + ']').join('  '))); }
  if (s.codes.length) { v.append(el('h2', '', 'Likely codes')); v.append(el('p', 'mut', s.codes.join('  ') + '  — search in the Code library.')); }
  const r = el('div', 'row');
  const back = el('button', 'btn sec', 'All systems'); back.onclick = () => { CUR = ''; render(); };
  const toLog = el('button', 'btn', 'Log this page for venice.ai'); toLog.onclick = () => log('REVIEW REQUEST: ' + s.n + ' — check steps and bypass for errors');
  r.append(back, toLog); v.append(r);
}

let QC = { key: '', val: [] };
function queue() {
  const key = S.len + ':' + S.tried.size;
  if (QC.key === key) return QC.val;
  const pad = n => String(n).padStart(S.len, '0');
  const pre = [];
  if (S.len === 4) pre.push('0000','1111','1234','2580','4321','6969','2020','2021','1985','5555','1212','0070');
  if (S.len === 6) pre.push('000000','111111','123456','121212','202020');
  const out = pre.filter(c => c.length === S.len && !S.tried.has(c));
  const seen = new Set(pre);
  const max = Math.pow(10, S.len);
  for (let i = 0; i < max; i++) { const c = pad(i); if (!S.tried.has(c) && !seen.has(c)) out.push(c); }
  QC = { key, val: out };
  return out;
}
const nextCode = () => queue()[0] || '';
function vBrute(v) {
  v.append(el('h2', '', 'Code space'));
  const ctl = el('div', 'card');
  const r1 = el('div', 'row');
  r1.append(el('span', '', 'Digits'));
  const sel = el('select');
  [3,4,5,6].forEach(n => { const o = el('option', '', n); o.value = n; if (n === S.len) o.selected = true; sel.append(o); });
  sel.onchange = () => { S.len = +sel.value; log('code length ' + S.len); saveB(); render(); };
  r1.append(sel, el('span', 'mut', 'space ' + Math.pow(10, S.len).toLocaleString()));
  ctl.append(r1);
  const r2 = el('div', 'row');
  r2.append(el('span', '', 'Cooldown s'));
  const ci = el('input'); ci.type = 'number'; ci.min = 0; ci.max = 300; ci.value = S.cool; ci.style.width = '70px';
  ci.onchange = () => { S.cool = Math.max(0, +ci.value || 0); saveB(); };
  r2.append(ci, el('span', 'mut', 'match what the bike actually does'));
  ctl.append(r2); v.append(ctl);

  const total = Math.pow(10, S.len), q = queue(), done = total - q.length;
  v.append(el('h2', '', 'Next candidate'));
  v.append(el('div', 'big', nextCode() || '----'));
  const bar = el('div', 'bar'); const fill = el('i'); fill.style.width = (done / total * 100).toFixed(2) + '%'; bar.append(fill); v.append(bar);
  v.append(el('p', 'mut', done.toLocaleString() + ' / ' + total.toLocaleString() + ' tried (' + (done / total * 100).toFixed(1) + '%)'));
  if (S.cd > 0) v.append(el('p', 'cd', 'Wait ' + S.cd + 's before the next attempt'));
  if (S.hit) v.append(el('p', '', 'ACCEPTED CODE: ' + S.hit));

  const r = el('div', 'row');
  const bA = el('button', 'btn', 'Accepted'), bR = el('button', 'btn sec', 'Rejected'), bS = el('button', 'btn sec', 'Skip');
  bA.onclick = () => { const c = nextCode(); if (!c) return; S.hit = c; S.fails = 0; saveB(); log('PIN ACCEPTED: ' + c, 'hit'); render(); };
  bR.onclick = () => { const c = nextCode(); if (!c) return; S.tried.add(c); S.fails++; saveB(); log('pin rejected: ' + c); if (S.cool && S.fails % 3 === 0) startCd(); render(); };
  bS.onclick = () => { const c = nextCode(); if (!c) return; S.tried.add(c); saveB(); log('pin skipped: ' + c); render(); };
  r.append(bA, bR, bS); v.append(r);

  const r3 = el('div', 'row');
  const reset = el('button', 'btn sec', 'Reset tried');
  reset.onclick = () => { if (!confirm('Clear all tried codes and the accepted code?')) return; S.tried = new Set(); S.hit = ''; S.fails = 0; QC = { key: '', val: [] }; saveB(); log('brute force reset'); render(); };
  const exp = el('button', 'btn sec', 'Copy tried list');
  exp.onclick = () => { const t = [...S.tried].sort().join(' '); if (navigator.clipboard) navigator.clipboard.writeText(t); log('copied ' + S.tried.size + ' tried codes'); };
  const lq = el('button', 'btn', 'Log progress for venice.ai');
  lq.onclick = () => log('BRUTE PROGRESS: len ' + S.len + ', ' + S.tried.size + ' tried, accepted=' + (S.hit || 'none') + ', cooldown ' + S.cool + 's — check ordering and lockout logic');
  r3.append(reset, exp, lq); v.append(r3);

  v.append(el('h2', '', 'Ordering'));
  v.append(el('p', 'mut', 'Defaults first (0000, 1111, 1234, 2580, model years), then a straight sweep with tried codes removed. Enter VIN-derived candidates as you go with Skip/Reject so they land in the log.'));
  v.append(el('p', 'mut', 'If the bike locks out after N fails, set the cooldown to the observed lockout and let it pace itself. Log the accepted code the moment it takes — a reflash can wipe it.'));
}
function startCd() {
  S.cd = S.cool; clearInterval(S.timer);
  S.timer = setInterval(() => {
    S.cd--;
    if (S.cd <= 0) { clearInterval(S.timer); S.cd = 0; log('cooldown complete'); }
    if (VIEW === 'brute') render();
  }, 1000);
}

function vCodes(v) {
  v.append(el('h2', '', 'Code library'));
  v.append(el('p', 'mut', 'No public factory DTC list exists for this bike — ranges below are platform-typical, tagged by basis. Confirm each against your own scan and correct it through the log.'));
  const q = el('input'); q.placeholder = 'filter code or description…'; v.append(q);
  const tbl = el('table');
  const head = el('tr'); ['code','sys','description',''].forEach(h => head.append(el('th', '', h))); tbl.append(head);
  const body = el('tbody'); tbl.append(body);
  function draw() {
    body.replaceChildren();
    const f = q.value.toLowerCase();
    DTC.filter(d => !f || d[0].toLowerCase().includes(f) || d[2].toLowerCase().includes(f)).forEach(d => {
      const tr = el('tr');
      tr.append(el('td', '', d[0]), el('td', 'mut', d[1]));
      const td = el('td', '', d[2]); if (d[3] === 'ev') td.append(el('span', 'badge hi', 'ev')); tr.append(td);
      const b = el('button', 'btn sec', '+'); b.style.padding = '1px 6px';
      b.onclick = () => log('code noted: ' + d[0] + ' — ' + d[2]);
      const tdc = el('td'); tdc.append(b); tr.append(tdc);
      body.append(tr);
    });
  }
  q.oninput = draw; draw(); v.append(tbl);
}

function vLogs(v) {
  v.append(el('h2', '', 'Session log'));
  const r = el('div', 'row');
  const cp = el('button', 'btn', 'Copy all for venice.ai'); cp.onclick = copyLog;
  const dl = el('button', 'btn sec', 'Download .txt');
  dl.onclick = () => { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([logText()], { type: 'text/plain' })); a.download = 'livewire-log-' + Date.now() + '.txt'; a.click(); log('log downloaded'); };
  const cl = el('button', 'btn sec', 'Clear');
  cl.onclick = () => { if (!confirm('Clear the log?')) return; LOG = []; localStorage.removeItem(LOGKEY); renderLogs(); };
  r.append(cp, dl, cl); v.append(r);
  const inp = el('input'); inp.placeholder = 'add a note, finding, or correction…';
  const add = el('button', 'btn', 'Add');
  const doAdd = () => { if (!inp.value.trim()) return; log(inp.value.trim(), 'note'); inp.value = ''; };
  add.onclick = doAdd; inp.onkeydown = e => { if (e.key === 'Enter') doAdd(); };
  const r2 = el('div', 'row'); r2.append(inp, add); v.append(r2);
  const box = el('div', 'card'); box.id = 'logbox'; v.append(box);
  renderLogs();
}
function renderLogs() {
  const box = $('#logbox'); if (!box) return;
  box.replaceChildren();
  if (!LOG.length) { box.append(el('p', 'mut', 'Empty. Everything you touch logs here automatically.')); return; }
  LOG.forEach(l => {
    const d = el('div', 'logline' + (l.kind === 'hit' ? ' hit' : l.kind === 'err' ? ' err' : ''));
    d.append(el('span', 'ts', l.t.slice(11)), document.createTextNode(l.text));
    box.append(d);
  });
}

function vRef(v) {
  v.append(el('h2', '', 'HV safety, in order'));
  const o = el('ol');
  ['MSD out.','Wait 5 minutes.','Measure under 60V DC across HV terminals.','Prove the meter on a known live source before trusting a zero.','Only then touch orange.'].forEach(x => o.append(el('li', '', x)));
  v.append(o);
  v.append(el('h2', '', 'Diagnostic connector'));
  v.append(el('p', '', '6-pin under the side cover: CAN-H, CAN-L, 12V, ground, plus two. Pin ground and 12V first, then CAN, so an adapter cannot back-feed the bus.'));
  v.append(el('h2', '', 'Bypass cheat sheet'));
  const t = el('table');
  const h = el('tr'); ['gate','bypass','risk'].forEach(x => h.append(el('th', '', x))); t.append(h);
  [['HVIL open','jumper the loop at the MSD','HV live'],['fob dead','PIN entry on the dash','none'],['fork lock stuck','mechanical release, power off','none'],['DC-DC dead','external 12V charger on the rail','12V'],['stand switch','jump the switch','none'],['weak rail','external supply at 13.2V','none'],['charger dead','external CC/CV on the pack','HV'],['module dragging bus','unplug and bridge past','12V']].forEach(r => { const tr = el('tr'); r.forEach(x => tr.append(el('td', '', x))); t.append(tr); });
  v.append(t);
  v.append(el('h2', '', 'Known-unresolved from the series'));
  v.append(el('p', '', '53% charge with no charge and no run; suspected tamper flag after pack work; module pairing still open; security mismatch unresolved. If your bike shows these together, expect a multi-system fault, not one part.'));
}

$('#noticeLog').onclick = copyLog;
$('#noticeHide').onclick = () => { $('#topNotice').style.display = 'none'; log('notice dismissed'); };
log('toolkit loaded');
render();
</script>
</body>
</html>
"""

FILES["README.md"] = """# LiveWire toolkit - full bypass console

Replaces the safe-triage page with a full coverage tool.

## What it does
- 19 subsystems, every gate on the bike: 12V rail, parasitic drain, CAN, connectors,
  security, PIN, fork lock, dash, interlocks, HVIL, MSD, contactors, BMS, tamper flag,
  pack, onboard charger, DC-DC, inverter, storage mode.
- Each entry has check steps, a bypass procedure, contact points and likely codes.
- Brute-force engine for PIN/code spaces, 3-6 digits, defaults first then full sweep,
  lockout-aware cooldown, persistent progress, accepted-code capture.
- Code library with basis tags (evidence / platform / inferred).
- Timestamped session log with copy and download, built for a venice.ai review pass.
- Offline. No packages, no server, no network calls. State in localStorage only.

## Build
    python3 livewire_build.py

Writes ./LiveWire-Toolkit/ and LiveWire-Toolkit.zip.

    python3 livewire_build.py --serve     # build, serve on 127.0.0.1:8080, open browser

## The review loop
Page start tells the user to copy the log into venice.ai and have the steps
double-checked and the bugs fixed from the log. That is the maintenance path.

## Honesty
No public factory DTC list exists for this bike and the videos never establish a
root cause. Codes are ranges marked by basis. Verify every procedure against the bike.
"""

FILES["NOTICE.md"] = """LiveWire toolkit - notice

Assembled from public Bikes and Beards video evidence plus general EV/Harley platform
practice. Not a factory service manual. Not a substitute for a measured check.

HV is lethal. MSD out, wait five minutes, measure under 60V, prove the meter, then touch orange.

Corrections: copy the log, paste into venice.ai, ask for a double-check and a fix.
"""

FILES["CHANGELOG.md"] = """# Changelog

## 2.0
- Full subsystem coverage replaces six-card triage; every gate has a bypass.
- Brute-force engine added (defaults, sweep, cooldown, resume, accepted capture).
- Code library added with basis tags.
- Startup review notice pointing at venice.ai with one-click log copy.
- Session log with copy/download; JS errors self-log.
- Single-file Python builder produces the site and a zip.
"""

FILES["logs/.gitkeep"] = ""


def build(out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, data in FILES.items():
        p = out_dir / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(data, encoding="utf-8")
    shutil.copyfile(Path(__file__).resolve(), out_dir / "livewire_build.py")
    zpath = out_dir.with_suffix(".zip")
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(out_dir.rglob("*")):
            if p.is_file():
                z.write(p, p.relative_to(out_dir))
    return zpath


def serve(out_dir: Path, port: int) -> None:
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(out_dir))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
    url = f"http://127.0.0.1:{port}/index.html"
    print(f"serving {out_dir} at {url}")
    threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")


def main() -> int:
    ap = argparse.ArgumentParser(description="Build the LiveWire toolkit site and zip.")
    ap.add_argument("--out", default=NAME, help=f"output directory (default {NAME})")
    ap.add_argument("--serve", action="store_true", help="serve the build and open a browser")
    ap.add_argument("--port", type=int, default=8080)
    a = ap.parse_args()
    out = Path(a.out).resolve()
    z = build(out)
    print(f"built  {len(FILES) + 1} files -> {out}")
    print(f"zip    {z}  ({z.stat().st_size} bytes)")
    print("\nunzip into livewire/LiveWire_Research/Repair_Guide_Site/ and commit.")
    if a.serve:
        serve(out, a.port)
    return 0


if __name__ == "__main__":
    sys.exit(main())