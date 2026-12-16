'use strict';
const $ = selector => document.querySelector(selector);
const $$ = selector => [...document.querySelectorAll(selector)];
const {page, kind} = document.body.dataset;
const storageKey = 'hub-academy:v1:' + new URL('.', location.href).pathname;
const empty = () => ({version: 1, font: 19, mode: 'light', books: {}});
const validId = id => /^[a-z0-9]+(-[a-z0-9]+)*$/.test(id);
const object = x => x && typeof x === 'object' && !Array.isArray(x);

function parseBackup(text) {
  const x = JSON.parse(text);
  if (x.version !== 1 || !['light','dark'].includes(x.mode) ||
      !Number.isInteger(x.font) || x.font < 16 || x.font > 26 || !object(x.books)) throw Error();
  const clean = {...empty(), mode:x.mode, font:x.font};
  for (const [id,b] of Object.entries(x.books)) {
    if (!validId(id) || !object(b) || typeof b.saved !== 'boolean' ||
        typeof b.note !== 'string' || !Number.isFinite(b.progress) ||
        b.progress < 0 || b.progress > 1 || !Number.isSafeInteger(b.time)) throw Error();
    clean.books[id] = {saved:b.saved, note:b.note, progress:b.progress, time:b.time};
  }
  return clean;
}

function warn() {
  $('#warning').hidden = false;
  $('#warning').textContent = 'Không thể lưu dữ liệu trong trình duyệt. Hãy tải bản sao trước khi rời trang.';
}

let data = empty();
try {
  const stored = localStorage.getItem(storageKey);
  if (stored) data = parseBackup(stored);
} catch { warn(); }

// Avoid writing an old tab's entire snapshot on top of newer notes.
let snapshot = JSON.stringify(data);
function mergeChanges() {
  const stored = localStorage.getItem(storageKey);
  if (!stored || stored === snapshot) return;
  const remote = parseBackup(stored);
  const old = JSON.parse(snapshot);
  for (const key of ['mode','font']) {
    if (data[key] === old[key]) data[key] = remote[key];
  }
  for (const [id,b] of Object.entries(remote.books)) {
    const local = book(id);
    const previous = old.books[id] || {saved:false,note:'',progress:0,time:0};
    for (const key of Object.keys(b)) {
      if (local[key] === previous[key]) local[key] = b[key];
    }
  }
}

function persist() {
  try {
    mergeChanges();
    snapshot = JSON.stringify(data);
    localStorage.setItem(storageKey, snapshot);
    return true;
  } catch { warn(); return false; }
}
function book(id) {
  if (!Object.hasOwn(data.books,id)) data.books[id] = {saved:false,note:'',progress:0,time:0};
  return data.books[id];
}
function settings() {
  document.documentElement.dataset.theme = data.mode;
  document.documentElement.style.setProperty('--reading', data.font + 'px');
  $('#font').value = data.font;
  $('#size').value = data.font + ' px';
  $('#mode').value = data.mode;
  $('#theme').setAttribute('aria-pressed', data.mode === 'dark');
}
settings();
$('#menu').onclick = e => e.currentTarget.setAttribute('aria-expanded', $('#nav').classList.toggle('open'));
$('#settings').onclick = () => $('#prefs').showModal();
$('#theme').onclick = () => {
  data.mode = data.mode === 'dark' ? 'light' : 'dark';
  settings(); persist();
};
$('#mode').onchange = e => { data.mode = e.target.value; settings(); persist(); };
$('#font').oninput = e => { data.font = +e.target.value; settings(); persist(); };
$('#backup').onclick = () => {
  const url = URL.createObjectURL(new Blob([JSON.stringify(data,null,2)], {type:'application/json'}));
  const link = document.createElement('a');
  link.href = url;
  link.download = 'hub-academy.json';
  link.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
};
$('#restore').onclick = () => $('#file').click();
let restoring = false;
$('#file').onchange = async e => {
  const file = e.target.files[0];
  if (!file) return;
  e.target.value = '';
  try {
    const candidate = parseBackup(await file.text());
    if (!confirm('Thay toàn bộ dữ liệu hiện tại bằng bản sao này?')) return;
    localStorage.setItem(storageKey, JSON.stringify(candidate));
    restoring = true;
    location.reload();
  } catch {
    $('#notice').textContent = 'Không thể nhập. Kiểm tra định dạng tệp và dung lượng lưu trữ.';
  }
};

function bindSave(button) {
  const entry = book(button.dataset.save);
  const update = () => {
    button.setAttribute('aria-pressed',entry.saved);
    button.title = entry.saved ? 'Bỏ lưu' : 'Lưu bài';
    if (!button.classList.contains('bookmark')) button.textContent = entry.saved ? 'Đã lưu' : 'Lưu bài';
  };
  update();
  button.onclick = () => {
    entry.saved = !entry.saved;
    update(); persist();
    if (page === 'da-luu') display();
  };
}
$$('[data-save]').forEach(bindSave);
function responsive(selector, query) {
  const el = $(selector);
  if (!el) return;
  const media = matchMedia(query);
  const change = () => el.open = media.matches;
  change();
  media.addEventListener('change',change);
}
responsive('.side','(min-width: 981px)');
responsive('.toc','(min-width: 1201px)');

if (kind === 'lesson') {
  const entry = book(page);
  const area = $('#notes textarea');
  area.value = entry.note;
  $('#annotate').onclick = () => { $('#notes').showModal(); area.focus(); };
  area.oninput = () => {
    entry.note = area.value;
    $('#note-status').textContent = persist() ? 'Đã lưu trên thiết bị này.' : 'Chưa lưu được. Hãy tải bản sao.';
  };
  const extent = () => Math.max(1,document.documentElement.scrollHeight - innerHeight);
  let timer;
  const remember = () => {
    if (restoring) return;
    entry.progress = Math.min(1,Math.max(0,scrollY/extent()));
    entry.time = Date.now();
    persist();
  };
  window.addEventListener('load', () => {
    if (!location.hash && entry.progress && !scrollY) scrollTo(0,entry.progress*extent());
    window.addEventListener('scroll', () => {
      clearTimeout(timer);
      timer = setTimeout(remember,250);
    }, {passive:true});
    window.addEventListener('pagehide',remember);
  });
  $$('.toc a').forEach(a => a.onclick = () => {
    if (innerWidth <= 1200) $('.toc').open = false;
  });
}

$$('.quiz button').forEach(button => button.onclick = () => {
  const group = button.closest('fieldset');
  group.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed',b === button));
  group.querySelector('output').textContent = (button.dataset.correct === 'true' ? '' : 'Xem lại. ') + button.dataset.reply;
});
$$('.product input').forEach(input => {
  const fmt = n => Number(n).toLocaleString('vi-VN');
  input.oninput = () => {
    const {rate,unit} = input.dataset;
    input.closest('figure').querySelector('output').textContent =
      input.value + ' × ' + fmt(rate) + ' = ' + fmt(input.value*rate) + ' ' + unit;
  };
  input.oninput();
});

const fold = text => text.toLowerCase().normalize('NFD').replace(/\p{M}/gu,'').replaceAll('đ','d').trim();
function node(tag, text, parent) {
  const el = document.createElement(tag);
  el.textContent = text;
  parent.append(el);
  return el;
}
const names = {term:'Thuật ngữ', lesson:'Bài học', topic:'Chuyên đề', field:'Lĩnh vực'};
const results = $('#results');
const search = $('.search input');
let index = [];
function display() {
  const query = fold(search?.value || '');
  const words = query.split(/[^a-z0-9]+/).filter(Boolean);
  let rows = index;
  if (page === 'da-luu') {
    rows = index.filter(x => x.kind === 'lesson' && (book(x.id).saved || book(x.id).note.trim()));
  } else {
    if (page === 'thuat-ngu') rows = rows.filter(x => x.kind === 'term');
    else if (!query) rows = rows.filter(x => x.kind === 'lesson');
    rows = rows.filter(x => words.every(w => x.key.some(token => token.startsWith(w))))
      .sort((a,b) => Number(fold(b.title).includes(query))-Number(fold(a.title).includes(query)) ||
        a.title.localeCompare(b.title,'vi'));
  }
  results.replaceChildren();
  $('#count').textContent = rows.length ? rows.length + ' kết quả' :
    page === 'da-luu' ? 'Bạn chưa lưu bài hoặc viết ghi chú.' : 'Chưa tìm thấy kết quả. Thử một từ khóa ngắn hơn.';
  for (const row of rows) {
    const item = node('article','',results);
    node('small', [names[row.kind],row.domain].filter(Boolean).join(' · '),item);
    node('a',row.title,node('h2','',item)).href = row.url;
    node('p',row.summary,item);
    if (page === 'da-luu') {
      if (book(row.id).note.trim()) node('blockquote',book(row.id).note,item);
      const button = node('button','',item);
      button.dataset.save = row.id;
      bindSave(button);
    }
  }
  if (!rows.length) node('a','Đến thư viện →',results).href = 'thu-vien.html';
}
async function loadIndex() {
  const response = await fetch('index.json');
  if (!response.ok) throw Error();
  index = await response.json();
  if (!results) {
    const last = index.filter(x => x.kind==='lesson' && data.books[x.id]?.progress > 0 &&
      data.books[x.id].progress < .99).sort((a,b) => book(b.id).time-book(a.id).time)[0];
    if (last) node('a','Đọc tiếp · ' + last.title + ' →',$('#resume')).href = last.url;
    return;
  }
  index.forEach(x => x.key = fold([x.title,x.domain,x.summary,x.text].join(' ')).split(/[^a-z0-9]+/));
  if (search) {
    search.value = new URLSearchParams(location.search).get('q') || '';
    search.form.action = location.pathname;
    search.oninput = () => {
      history.replaceState(null,'',location.pathname + '?q=' + encodeURIComponent(search.value));
      display();
    };
    search.form.onsubmit = e => { e.preventDefault(); display(); };
    if (page==='tim-kiem' && !search.value) search.focus();
  }
  display();
}
if (results || ($('#resume') && Object.keys(data.books).some(id => book(id).progress))) {
  loadIndex().catch(() => { if (results) $('#count').textContent = 'Không tải được chỉ mục. Hãy thử tải lại trang.'; });
}

// Back navigation can revive a page from the browser cache with stale controls.
window.addEventListener('pageshow', e => {
  if (e.persisted) {
    try {
      if (localStorage.getItem(storageKey) !== snapshot) location.reload();
    } catch { warn(); }
  }
});
