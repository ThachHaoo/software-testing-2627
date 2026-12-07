// Chạy Newman cho một API của HW06: khởi động lại backend (CSDL về seed) → chạy → HTML + log CLI.
//   npm run official:profile | official:coupon | official:order
//   node scripts/run_newman.mjs <api-dir> [--out <thư mục>] [--force]
// Mặc định ghi vào newman/official/: <api-dir>.html, <api-dir>.log. Đã có report → dừng, trừ khi --force.
// Report JSON (50–160 MB, cần cho bước 7 Excel) luôn nằm trong newman/_trial/, không commit.
// Backend: ../../eshop-sut/backend, đổi bằng biến môi trường ESHOP_BACKEND. Chạy xong backend vẫn bật.
import { execFileSync, spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { stripVTControlCharacters } from 'node:util';

const HW = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const APIS = ['api1-profile', 'api2-coupon', 'api3-order-status'];
const PORT = 3000;
const die = msg => { console.error(`DỪNG: ${msg}`); process.exit(2); };
const sleep = ms => new Promise(r => setTimeout(r, ms));
const git = (cwd, ...a) => execFileSync('git', a, { cwd, encoding: 'utf8' }).trim();
const ps = cmd => execFileSync('powershell', ['-NoProfile', '-Command', cmd], { encoding: 'utf8' }).trim();

const args = process.argv.slice(2);
const api = args[0];
if (!APIS.includes(api)) die(`api-dir phải là một trong: ${APIS.join(', ')}`);
const o = args.indexOf('--out');
if (o > 0 && !args[o + 1]) die('--out thiếu thư mục');
const official = path.join(HW, 'newman', 'official');
const out = o > 0 ? path.resolve(args[o + 1]) : official;
const raw = out === official ? path.join(HW, 'newman', '_trial', 'official') : out;
const html = path.join(out, `${api}.html`);
const backend = path.resolve(process.env.ESHOP_BACKEND || path.join(HW, '..', '..', 'eshop-sut', 'backend'));
if (!fs.existsSync(path.join(backend, 'server.js'))) die(`không thấy ${backend}${path.sep}server.js (đặt ESHOP_BACKEND)`);
if (fs.existsSync(html) && !args.includes('--force')) die(`đã có ${html}; muốn chạy đè thì thêm -- --force`);
// CPN-DOM-20..22 dùng ngày UTC; backend so theo giờ máy. Chỉ tin được khi hai ngày trùng nhau (A-19 của Coupon).
const now = new Date();
if (api === 'api2-coupon' && now.getDate() !== now.getUTCDate()) {
  if (out === official) die('ngày giờ máy khác ngày UTC → chạy Coupon trong khoảng 07:00–24:00 giờ Việt Nam (A-19)');
  console.warn('CẢNH BÁO: ngày giờ máy khác ngày UTC, CPN-DOM-20..22 không đáng tin (A-19)');
}

// --- khởi động lại backend ---
const up = async () => { try { return (await fetch(`http://localhost:${PORT}/api/products`, { signal: AbortSignal.timeout(2000) })).ok; } catch { return false; } };
const pid = ps(`(Get-NetTCPConnection -State Listen -LocalPort ${PORT} -ErrorAction SilentlyContinue | Select-Object -First 1).OwningProcess`);
if (pid) {
  const cmd = ps(`(Get-CimInstance Win32_Process -Filter 'ProcessId=${pid}').CommandLine`);
  if (!/server\.js/.test(cmd)) die(`cổng ${PORT} do tiến trình khác giữ: ${cmd}`);
  process.kill(Number(pid));
  for (let i = 0; i < 20 && await up(); i++) await sleep(250);
}
fs.mkdirSync(out, { recursive: true });
fs.mkdirSync(raw, { recursive: true });
const beLog = fs.openSync(path.join(raw, `${api}.backend.log`), 'w');
spawn(process.execPath, ['server.js'], { cwd: backend, detached: true, windowsHide: true, stdio: ['ignore', beLog, beLog] }).unref();
let ready = false;
for (let i = 0; i < 60 && !ready; i++) { await sleep(500); ready = await up(); }
if (!ready) die(`backend không lên sau 30 s, xem ${path.join(raw, `${api}.backend.log`)}`);
await sleep(1000); // chờ seed xong

// --- chạy Newman, in ra màn hình và ghi log ---
const log = fs.createWriteStream(path.join(out, `${api}.log`));
const tee = s => { process.stdout.write(s); log.write(stripVTControlCharacters(s)); };
tee(`HW06 ${api} – MSSV 23120255 – ${now.toLocaleString('sv-SE')}\n`);
tee(`SUT ${git(backend, 'rev-parse', '--short', 'HEAD')} · server.js ${git(backend, 'status', '--short', 'server.js') ? 'ĐÃ SỬA' : 'không đổi'} · bài nộp ${git(HW, 'rev-parse', '--short', 'HEAD')}\n`);
const nm = spawn(process.execPath, [path.join(HW, 'node_modules', 'newman', 'bin', 'newman.js'), 'run', 'postman/HW06_API.postman_collection.json',
  '-e', 'postman/env.local.json', '--folder', '00-setup', '--folder', api, '--color', 'on', '-r', 'cli,htmlextra,json',
  '--reporter-json-export', path.join(raw, `${api}.json`), '--reporter-htmlextra-export', html,
  '--reporter-htmlextra-title', `HW06 ${api} – EShop (23120255)`], { cwd: HW });
for (const s of [nm.stdout, nm.stderr]) { s.setEncoding('utf8'); s.on('data', tee); }
const code = await new Promise((ok, bad) => { nm.on('close', ok); nm.on('error', bad); });
const made = fs.existsSync(html) ? `${(fs.statSync(html).size / 1048576).toFixed(1)} MB` : 'KHÔNG CÓ';
tee(`\nNewman exit ${code}${code === 1 ? ' (có assertion fail)' : ''} · HTML ${path.relative(HW, html)}: ${made}\n`);
await new Promise(r => log.end(r));
process.exitCode = code;
