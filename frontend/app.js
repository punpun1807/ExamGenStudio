'use strict';

const $ = id => document.getElementById(id);
const esc = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const paths = {
  home:'<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
  bank:'<path d="M4 5.5c3-1 5.5-.5 8 1.5 2.5-2 5-2.5 8-1.5v13c-3-1-5.5-.5-8 1.5-2.5-2-5-2.5-8-1.5z"/><path d="M12 7v13"/>',
  create:'<path d="M6 3h9l5 5v12a1 1 0 0 1-1 1H6a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z"/><path d="M14 3v6h6M8 14h8m-4-4v8"/>',
  codes:'<path d="m8 6-5 6 5 6m8-12 5 6-5 6m-3-15-2 18"/>',
  room:'<rect x="3" y="4" width="7" height="7" rx="1.4"/><rect x="14" y="4" width="7" height="7" rx="1.4"/><rect x="3" y="15" width="7" height="6" rx="1.4"/><rect x="14" y="15" width="7" height="6" rx="1.4"/>',
  pdf:'<path d="M6 3h9l5 5v12a1 1 0 0 1-1 1H6a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2zM14 3v6h6M8 15h8m-8 3h5"/>',
  grade:'<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V2h6v2M8 11l2 2 5-5m-7 9h8"/>',
  chart:'<path d="M4 3v17h17M8 16v-5m5 5V6m5 10V9"/>',
  history:'<path d="M3 12a9 9 0 1 0 3-6.7L3 8m0-5v5h5M12 7v5l4 2"/>',
  layers:'<path d="m12 3 9 5-9 5-9-5 9-5Zm-9 9 9 5 9-5m-18 4 9 5 9-5"/>',
  users:'<circle cx="9" cy="8" r="3"/><path d="M3 20v-2a6 6 0 0 1 12 0v2M16 5a3 3 0 0 1 0 6m2 3a5 5 0 0 1 3 5v1"/>',
  plus:'<path d="M12 5v14M5 12h14"/>',
  arrow:'<path d="m9 6 6 6-6 6"/>',
  right:'<path d="M4 12h16m-6-6 6 6-6 6"/>',
  download:'<path d="M12 3v12m-5-5 5 5 5-5M4 17v4h16v-4"/>',
  close:'<path d="m6 6 12 12M18 6 6 18"/>',
  menu:'<path d="M3 6h18M3 12h18M3 18h18"/>',
  edit:'<path d="m4 20 4-1 12-12-3-3L5 16l-1 4Zm11-14 3 3"/>',
  trash:'<path d="M4 7h16M9 7V4h6v3M6 7l1 14h10l1-14M10 11v6m4-6v6"/>',
  check:'<path d="m4 12 5 5L20 6"/>',
  target:'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>'
};
function icon(name, cls='') {
  return '<svg class="'+cls+'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+(paths[name] || '')+'</svg>';
}
const nav = [
  ['overview','Tổng quan','home'],['bank','Ngân hàng câu hỏi','bank'],['create','Tạo đề thi','create'],
  ['codes','Kiểm tra mã đề','codes'],['room','Sơ đồ phòng thi','room'],['pdf','Xuất PDF','pdf'],
  ['grade','Chấm bài','grade'],['analysis','Phân tích IRT','chart'],['history','Lịch sử kỳ thi','history']
];
const topics = ['Số học','Tổ hợp','Đồ thị'], levels = ['Cơ bản','Vận dụng'];
const state = {page:'overview', overview:null, exam:null, selected:null, bankPage:1, bankItems:[], filters:{}, token:0};
const fmt = n => Number(n).toLocaleString('vi-VN');
const dateFmt = s => new Date(s).toLocaleDateString('vi-VN',{day:'2-digit',month:'2-digit',year:'numeric'});
const btn = (label, action, sym='', primary=false) => '<button class="btn '+(primary?'primary':'')+'" data-action="'+action+'">'+(sym?icon(sym):'')+label+'</button>';
const head = (title, sub, action='') => '<div class="page-heading"><div><h1>'+title+'</h1><p class="subheading">'+sub+'</p></div>'+action+'</div>';
const cardHead = (title, sub='', right='') => '<div class="card-header"><div><h2>'+title+'</h2>'+(sub?'<p class="card-sub">'+sub+'</p>':'')+'</div>'+right+'</div>';
let toastTimer;
function toast(message, error=false) {
  $('toast').textContent = message;
  $('toast').className = 'show'+(error?' error':'');
  clearTimeout(toastTimer); toastTimer=setTimeout(()=>$('toast').className='', 4200);
}
async function api(path, options={}) {
  const response = await fetch('/api'+path, { ...options, headers:{'Content-Type':'application/json',...options.headers} });
  if (!response.ok) {
    let detail = 'Không thể hoàn tất thao tác.';
    try { const data=await response.json(); if(typeof data.detail==='string') detail=data.detail; } catch (_) {}
    throw Error(detail);
  }
  return response;
}
const get = async path => (await api(path)).json();
const send = async (path, data={}, method='POST') => (await api(path,{method,body:JSON.stringify(data)})).json();
async function task(fn, button) {
  if(button) button.disabled=true;
  try { await fn(); } catch(e) { toast(e.message,true); }
  finally { if(button) button.disabled=false; }
}
function navigation() {
  const markup = entries => entries.map(([id,label,sym])=>'<a class="nav-link '+(state.page===id?'active':'')+'" href="#'+id+'" '+(state.page===id?'aria-current="page"':'')+'>'+icon(sym)+label+'</a>').join('');
  $('navigation').innerHTML=markup(nav.slice(0,4));
  $('tools-navigation').innerHTML=markup(nav.slice(4));
  $('crumb').textContent=nav.find(x=>x[0]===state.page)[1];
}
function heroArt() {
  let seats='';
  for(let r=0;r<4;r++) for(let c=0;c<7;c++) {
    let x=35+c*33+r*15,y=76+r*19-c*5;
    let color=['#64a9f5','#59c9c1','#9baaf5','#efb76d'][(r%2)*2+c%2];
    seats+='<g transform="translate('+x+' '+y+')"><path d="m0 0 16 -3 8 6 -16 3Z" fill="'+color+'" stroke="#c0e2ff" stroke-opacity=".48"/><path d="m8 6 16 -3v5L8 11Z" fill="#4384c6"/><path d="m0 0 8 6v5L0 5Z" fill="#3674b3"/></g>';
  }
  return '<svg class="hero-art" viewBox="0 0 360 180" preserveAspectRatio="xMidYMid meet" aria-hidden="true"><defs><linearGradient id="plane" x1="0" x2="1"><stop stop-color="#3678bd" stop-opacity=".18"/><stop offset="1" stop-color="#5ba9f5" stop-opacity=".35"/></linearGradient></defs><path d="M8 77 253 32 349 104 104 153Z" fill="url(#plane)" stroke="#76a9e4" stroke-opacity=".5"/><path d="M104 153 349 104v6L104 160 8 84v-7Z" fill="#1d548c" stroke="#5c96d0" stroke-opacity=".55"/>'+seats+'<path d="m95 151 8 6 16-3" fill="none" stroke="#8bcaff" stroke-width="1.5"/></svg>';
}
function activityChart(exams) {
  let now=new Date(), months=[];
  for(let i=5;i>=0;i--) {
    let d=new Date(now.getFullYear(),now.getMonth()-i,1);
    let items=exams.filter(e=>{let x=new Date(e.created);return x.getFullYear()===d.getFullYear()&&x.getMonth()===d.getMonth()});
    months.push({label:'T'+(d.getMonth()+1),exams:items.length,codes:items.reduce((a,e)=>a+e.codes,0)});
  }
  const max=Math.max(5,Math.ceil(Math.max(...months.map(m=>m.codes),...months.map(m=>m.exams))/5)*5);
  let grid='',bars='';
  for(let i=0;i<=4;i++) {
    let y=151-i*32;
    grid+='<line x1="39" y1="'+y+'" x2="474" y2="'+y+'" stroke="#e3eaf3" stroke-dasharray="'+(i?'3 4':'0')+'"/><text x="30" y="'+(y+4)+'" text-anchor="end" fill="#78879d" font-size="11">'+(max*i/4).toLocaleString('vi-VN',{maximumFractionDigits:1})+'</text>';
  }
  months.forEach((m,i)=>{
    let x=53+i*70, h=m.codes/max*128, h2=m.exams/max*128;
    bars+='<g><title>'+m.label+': '+m.codes+' mã đề, '+m.exams+' kỳ thi</title><rect x="'+x+'" y="'+(151-h)+'" width="19" height="'+h+'" rx="4" fill="#3478e6"/><rect x="'+(x+23)+'" y="'+(151-h2)+'" width="19" height="'+h2+'" rx="4" fill="#a9cbfa"/><text x="'+(x+21)+'" y="171" text-anchor="middle" font-size="11" fill="#65748c">'+m.label+'</text></g>';
  });
  return '<div class="chart-wrap"><svg viewBox="0 0 480 182" role="img" aria-label="Số mã đề và kỳ thi trong sáu tháng">'+grid+bars+'</svg></div>';
}
function recentTable(exams, all=false) {
  if(!exams.length) return '<div class="empty-state">Chưa có kỳ thi. Hãy tạo kỳ thi đầu tiên.</div>';
  return '<div class="table-wrap"><table><thead><tr><th>Kỳ thi</th><th>Ngày tạo</th><th>Mã đề</th><th>Trạng thái</th><th></th></tr></thead><tbody>'+
    exams.map(e=>'<tr><td><div class="table-name">'+esc(e.title)+'</div><div class="table-meta">'+e.questions+' câu hỏi</div></td><td>'+dateFmt(e.created)+'</td><td>'+e.codes+' mã</td><td><span class="pill '+(e.candidates?'good':'')+'">'+(e.candidates?'Đã chấm':'Đã tạo')+'</span></td><td><button class="text-btn" data-open="'+e.id+'">Mở '+icon('arrow')+'</button></td></tr>').join('')+'</tbody></table></div>';
}
function overviewPage() {
  const o=state.overview;
  const metrics=[
    ['bank','blue',o.questions,'Câu hỏi','Trong ngân hàng'],
    ['create','violet',o.exams,'Kỳ thi','Đã tạo trong hệ thống'],
    ['layers','teal',o.codes,'Mã đề','Đã sinh theo ma trận'],
    ['users','amber',o.candidates,'Lượt thí sinh','Từ các phiếu đã chấm']
  ].map(([sym,tone,num,label,note])=>'<div class="metric"><div class="metric-top"><span class="metric-icon tone-'+tone+'">'+icon(sym)+'</span></div><div class="metric-value">'+fmt(num)+'</div><div class="metric-label">'+label+'</div><div class="metric-note">'+note+'</div></div>').join('');
  const quick=[
    ['create','blue','Tạo đề thi','Thiết lập ma trận và sinh mã','create'],
    ['room','teal','Xếp phòng thi','Phân mã theo DSATUR','room'],
    ['grade','violet','Chấm phiếu','Nhập và đối chiếu CSV','grade'],
    ['chart','amber','Phân tích IRT','Ước lượng bằng EM','analysis']
  ].map(([sym,tone,label,sub,page])=>'<button class="quick-row" data-go="'+page+'"><span class="quick-icon tone-'+tone+'">'+icon(sym)+'</span><span><strong>'+label+'</strong><small>'+sub+'</small></span>'+icon('arrow','arrow')+'</button>').join('');
  return head('Tổng quan kỳ thi','Theo dõi và quản lý hoạt động khảo thí của bạn.',btn('Tạo kỳ thi','go-create','plus',true))+
    '<section class="hero"><div class="hero-copy"><div class="eyebrow">EXAMGEN STUDIO</div><h2>Trung tâm khảo thí</h2><p>Quản lý ngân hàng câu hỏi, sinh mã đề và bố trí phòng thi trong cùng một không gian.</p></div>'+heroArt()+'</section>'+
    '<section class="metrics">'+metrics+'</section>'+
    '<div class="dashboard-grid"><section class="card">'+cardHead('Hoạt động kỳ thi','Số liệu trong 6 tháng gần nhất','<div class="legend"><span><i></i>Mã đề</span><span><i class="alt"></i>Kỳ thi</span></div>')+activityChart(o.all)+'</section>'+
    '<section class="card">'+cardHead('Thao tác nhanh','Truy cập các bước thường dùng')+'<div class="quick-list">'+quick+'</div></section></div>'+
    '<section class="card">'+cardHead('Kỳ thi gần đây','Các kỳ thi được tạo mới nhất','<button class="text-btn" data-go="history">Xem lịch sử '+icon('right')+'</button>')+recentTable(o.recent)+'</section>';
}

function options(values, selected='', empty='') {
  return (empty?'<option value="">'+esc(empty)+'</option>':'')+values.map(v=>'<option value="'+esc(v)+'" '+(v===selected?'selected':'')+'>'+esc(v)+'</option>').join('');
}
function field(label, control, cls='') {
  return '<label class="field '+cls+'"><span>'+label+'</span>'+control+'</label>';
}
function bankPage() {
  const f=state.filters;
  return head('Ngân hàng câu hỏi','Tìm kiếm, phân loại và quản lý câu hỏi trắc nghiệm.',btn('Thêm câu hỏi','add-question','plus',true))+
    '<section class="card"><form id="bank-filter" class="filter-bar"><input name="search" placeholder="Tìm nội dung câu hỏi…" value="'+esc(f.search||'')+'"><select name="topic" aria-label="Chủ đề">'+options(topics,f.topic,'Tất cả chủ đề')+'</select><select name="level" aria-label="Mức độ">'+options(levels,f.level,'Tất cả mức độ')+'</select><button class="btn" type="submit">Lọc</button></form><div id="bank-table" class="loading">Đang tải câu hỏi…</div></section>';
}
async function loadBank() {
  const params=new URLSearchParams({...state.filters,page:state.bankPage,size:20});
  const data=await get('/questions?'+params);
  if(!$('bank-table')) return;
  state.bankItems=data.items;
  const pages=Math.max(1,Math.ceil(data.total/20));
  $('bank-table').innerHTML='<div class="card-header"><div><h2>Danh sách câu hỏi</h2><p class="card-sub">'+fmt(data.total)+' câu phù hợp</p></div></div>'+
    (data.items.length?'<div class="table-wrap"><table><thead><tr><th>ID</th><th>Nội dung</th><th>Chủ đề</th><th>Mức độ</th><th>Thao tác</th></tr></thead><tbody>'+
      data.items.map(q=>'<tr><td>#'+q.id+'</td><td class="question-text">'+esc(q.question)+'</td><td>'+esc(q.topic)+'</td><td><span class="pill">'+esc(q.level)+'</span></td><td><button class="text-btn" data-edit="'+q.id+'" title="Sửa">'+icon('edit')+'</button><button class="text-btn" data-delete="'+q.id+'" title="Xóa">'+icon('trash')+'</button></td></tr>').join('')+'</tbody></table></div>':'<div class="empty-state">Không có câu hỏi phù hợp.</div>')+
    '<div class="pager"><span>Trang '+state.bankPage+' / '+pages+'</span><div><button class="btn" data-page="-1" '+(state.bankPage<=1?'disabled':'')+'>Trước</button> <button class="btn" data-page="1" '+(state.bankPage>=pages?'disabled':'')+'>Sau</button></div></div>';
}
function questionModal(q={topic:topics[0],level:levels[0],question:'',options:['','','',''],correct:0}) {
  const dlg=$('modal');
  dlg.innerHTML='<div class="dialog-head"><h2>'+(q.id?'Sửa câu hỏi':'Thêm câu hỏi')+'</h2><button class="dialog-close" data-action="close-modal" aria-label="Đóng">'+icon('close')+'</button></div>'+
    '<form id="question-form" data-id="'+(q.id||'')+'"><div class="form-grid">'+
    field('Chủ đề','<select name="topic">'+options(topics,q.topic)+'</select>')+
    field('Mức độ','<select name="level">'+options(levels,q.level)+'</select>')+
    field('Nội dung','<textarea name="question" rows="3" required minlength="3">'+esc(q.question)+'</textarea>','full')+
    q.options.map((v,i)=>field('Phương án '+String.fromCharCode(65+i),'<input name="option'+i+'" required value="'+esc(v)+'">')).join('')+
    field('Đáp án đúng','<select name="correct">'+[0,1,2,3].map(i=>'<option value="'+i+'" '+(i===q.correct?'selected':'')+'>'+String.fromCharCode(65+i)+'</option>').join('')+'</select>','full')+
    '</div><div class="actions"><button class="btn primary" type="submit">'+icon('check')+'Lưu câu hỏi</button></div></form>';
  dlg.showModal();
}
function createPage() {
  return head('Tạo đề thi','Thiết lập ma trận câu hỏi và sinh các mã đề hoán vị.')+
    '<form id="create-form" class="stack"><section class="card">'+cardHead('Thông tin kỳ thi','Tên và tham số sinh mã đề')+
    '<div class="form-grid">'+field('Tên kỳ thi','<input name="title" required maxlength="120" value="Kiểm tra Toán rời rạc">','full')+
    field('Số mã đề','<input type="number" name="k" min="1" max="100" value="4" required>')+
    field('Khoảng cách Hamming tối thiểu','<input type="number" name="d" min="0" max="100" value="3" required>')+
    field('Hạt giống ngẫu nhiên','<input type="number" name="seed" value="42" required>')+'</div></section>'+
    '<section class="card">'+cardHead('Ma trận đề thi','Số câu lấy từ mỗi chủ đề và mức độ')+
    '<div class="matrix-grid">'+topics.flatMap(t=>levels.map(l=>'<label class="matrix-cell"><span>'+t+' · '+l+'</span><input type="number" min="0" max="100" name="count" data-topic="'+t+'" data-level="'+l+'" value="2" required></label>')).join('')+'</div>'+
    '<div class="actions"><button class="btn primary" type="submit">'+icon('create')+'Sinh mã đề</button><span class="hint" id="matrix-total">Tổng cộng 12 câu</span></div></section></form>';
}
function examPicker() {
  const exams=state.overview.all;
  return '<section class="card picker">'+field('Kỳ thi đang chọn','<select id="exam-picker">'+exams.map(e=>'<option value="'+e.id+'" '+(e.id===state.selected?'selected':'')+'>'+esc(e.title)+'</option>').join('')+'</select>')+'</section>';
}
function requireExam() {
  return '<section class="card empty-state">Chưa có kỳ thi. <button class="text-btn" data-go="create">Tạo kỳ thi '+icon('right')+'</button></section>';
}
function examPage(title,sub,body) {
  return head(title,sub)+(state.exam?'<div class="stack">'+examPicker()+body+'</div>':requireExam());
}
function codesPage() {
  let e=state.exam;
  if(!e) return examPage('Kiểm tra mã đề','Đối chiếu khoảng cách giữa các hoán vị câu hỏi.','');
  const codes=e.result.versions.map(v=>v.code), d=e.result.distances;
  return examPage('Kiểm tra mã đề','Khoảng cách Hamming được tính trên thứ tự câu hỏi của từng mã.',
    '<section class="card">'+cardHead('Ma trận khoảng cách','Đường chéo là khoảng cách của một mã với chính nó.')+
    '<div class="mini-stats"><div class="mini-stat"><b>'+e.codes+'</b><small>Mã đề</small></div><div class="mini-stat"><b>'+e.questions+'</b><small>Câu mỗi mã</small></div><div class="mini-stat"><b>'+e.min_distance+'</b><small>Khoảng cách nhỏ nhất</small></div></div>'+
    '<p class="hint" style="margin-bottom:10px">Ngưỡng yêu cầu: '+(e.result.required_distance??'—')+' vị trí. Màu xanh thể hiện các cặp đạt ngưỡng.</p>'+
    '<div class="code-list">'+codes.map(c=>'<span class="code-chip">'+c+'</span>').join('')+'</div>'+
    '<div class="table-wrap"><table class="distance-table"><thead><tr><th>Mã</th>'+codes.map(c=>'<th>'+c+'</th>').join('')+'</tr></thead><tbody>'+
    d.map((row,i)=>'<tr><th>'+codes[i]+'</th>'+row.map((v,j)=>'<td class="'+(i===j?'diag':v>=(e.result.required_distance??e.min_distance)?'good':'bad')+'">'+v+'</td>').join('')+'</tr>').join('')+'</tbody></table></div></section>'+
    '<section class="card">'+cardHead('Công cụ hoán vị','Tính số mất thứ tự, cận mã hoán vị và hình vuông Latin.')+
    '<form id="math-form"><div class="form-grid">'+field('Bậc hoán vị q','<input name="q" type="number" min="2" max="100" value="8" required>')+
    field('Khoảng cách d','<input name="d" type="number" min="1" max="100" value="3" required>')+
    field('Bậc Latin k','<input name="k" type="number" min="2" max="20" value="4" required>')+'</div><div class="actions"><button class="btn" type="submit">Tính toán</button></div></form><div id="math-result"></div></section>');
}
function parseBlocked(s) {
  if(!s.trim()) return [];
  return s.split(';').map(pair=>{
    let a=pair.trim().split(',').map(Number);
    if(a.length!==2 || a.some(n=>!Number.isInteger(n)||n<1)) throw Error('Nhập ghế trống theo dạng 1,2; 3,4.');
    return a;
  });
}
const seatColors=['#dbeaff','#d7f3e9','#eee3ff','#ffeacb','#fce0eb','#d8f2f4'];
function roomGrid(room) {
  if(!room) return '<div class="empty-state">Thiết lập phòng và bấm Xếp ghế DSATUR để xem sơ đồ.</div>';
  let map=new Map(room.seats.map(s=>[s.row+','+s.col,s])), cells='';
  for(let r=1;r<=room.rows;r++) for(let c=1;c<=room.cols;c++){
    let s=map.get(r+','+c);
    cells+=s?'<div class="seat" style="background:'+seatColors[s.color%seatColors.length]+'"><small>H'+r+' · C'+c+'</small><b>'+esc(s.code)+'</b></div>':'<div class="seat empty"><small>H'+r+' · C'+c+'</small>Trống</div>';
  }
  return '<div class="screen-label">BẢNG / BÀN GIÁM THỊ</div><div class="seat-grid" style="grid-template-columns:repeat('+room.cols+',minmax(45px,1fr))">'+cells+'</div>';
}
function roomPage() {
  let r=state.exam?.room;
  return examPage('Sơ đồ phòng thi','Bố trí mã đề sao cho các ghế kề ngang, dọc và chéo khác mã.',
    '<section class="card">'+cardHead('Thiết lập phòng','Nhập tọa độ các ghế không sử dụng nếu có.')+
    '<form id="room-form"><div class="form-grid">'+field('Số hàng','<input name="rows" type="number" min="1" max="100" value="'+(r?.rows||4)+'" required>')+
    field('Số cột','<input name="cols" type="number" min="1" max="100" value="'+(r?.cols||6)+'" required>')+
    field('Ghế trống','<input name="blocked" placeholder="Ví dụ 1,2; 3,4" value="'+esc(r?.blocked.map(x=>x.join(',')).join('; ')||'')+'">','full')+
    '</div><div class="actions"><button class="btn primary" type="submit">'+icon('room')+'Xếp ghế DSATUR</button></div></form></section>'+
    '<section class="card">'+cardHead('Sơ đồ chỗ ngồi',r?r.seats.length+' vị trí đã phân mã':'Kết quả bố trí',r?btn('Tải CSV','seat-csv','download'):'')+'<div class="table-wrap">'+roomGrid(r)+'</div></section>');
}
function pdfPage() {
  if(!state.exam) return examPage('Xuất PDF','Tải đề thi và đáp án để in hoặc lưu trữ.','');
  return examPage('Xuất PDF','Tải đề thi và đáp án để in hoặc lưu trữ.',
    '<section class="card">'+cardHead('Tài liệu kỳ thi','Chọn một mã đề hoặc toàn bộ mã đề.')+
    field('Mã đề','<select id="pdf-code"><option value="">Tất cả mã đề</option>'+state.exam.result.versions.map(v=>'<option>'+esc(v.code)+'</option>').join('')+'</select>')+
    '<div class="actions">'+btn('Tải đề thi PDF','pdf-paper','download',true)+btn('Tải đáp án PDF','pdf-key','download')+'</div></section>');
}
function gradePage() {
  const grades=state.exam?.grades||[];
  return examPage('Chấm bài','Nhập phiếu CSV và đối chiếu đáp án theo từng mã đề.',
    '<section class="card">'+cardHead('Nhập phiếu trả lời','CSV gồm id, code, Q1, Q2, … theo thứ tự trên đề.')+
    '<div class="form-grid">'+field('Chọn tệp CSV','<input id="csv-file" type="file" accept=".csv,text/csv">','full')+
    field('Nội dung CSV','<textarea id="csv-content" rows="6" placeholder="id,code,Q1,Q2,…"></textarea>','full')+'</div>'+
    '<div class="actions">'+btn('Tạo phiếu mẫu','sample','create')+btn('Chấm bài','grade-run','check',true)+'</div></section>'+
    '<section class="card">'+cardHead('Kết quả chấm',grades.length?grades.length+' phiếu đã lưu':'Chưa có phiếu đã chấm')+
    (grades.length?scoreChart(grades)+'<div class="table-wrap"><table><thead><tr><th>Thí sinh</th><th>Mã đề</th><th>Câu đúng</th><th>Điểm / 10</th></tr></thead><tbody>'+
    grades.slice(0,500).map(g=>'<tr><td>'+esc(g.id)+'</td><td>'+esc(g.code)+'</td><td>'+g.correct+' / '+g.total+'</td><td><span class="pill good">'+g.score.toFixed(2)+'</span></td></tr>').join('')+'</tbody></table></div>'+(grades.length>500?'<p class="hint">Hiển thị 500 phiếu đầu tiên.</p>':''):'<div class="empty-state">Kết quả sẽ xuất hiện sau khi chấm.</div>')+'</section>');
}
function scoreChart(grades) {
  const bins=Array(11).fill(0);
  grades.forEach(g=>bins[Math.min(10,Math.floor(g.score))]++);
  const max=Math.max(1,...bins);
  let marks='';
  for(let i=0;i<=4;i++){
    let y=138-i*29;
    marks+='<line x1="36" x2="474" y1="'+y+'" y2="'+y+'" stroke="#e0e8f2" stroke-dasharray="3 4"/><text x="28" y="'+(y+4)+'" text-anchor="end" fill="#697b94" font-size="11">'+Math.round(max*i/4)+'</text>';
  }
  bins.forEach((n,i)=>{
    let x=42+i*39,h=n/max*116;
    marks+='<rect x="'+x+'" y="'+(138-h)+'" width="25" height="'+h+'" rx="4" fill="#3478e6"><title>Điểm '+i+' · '+n+' phiếu</title></rect><text x="'+(x+12)+'" y="155" text-anchor="middle" font-size="11" fill="#697b94">'+i+'</text>';
  });
  return '<p class="hint">Phân bố điểm · nhóm theo phần nguyên</p><div class="chart-wrap"><svg viewBox="0 0 480 172" role="img" aria-label="Phân bố điểm thí sinh">'+marks+'</svg></div>';
}
function itemPlot(items) {
  const low=Math.min(-1,...items.map(i=>i.b)), high=Math.max(1,...items.map(i=>i.b));
  const x=b=>44+(b-low)/(high-low)*405, y=a=>156-a/4*130;
  let marks='';
  for(let i=0;i<=4;i++){
    marks+='<line x1="44" x2="449" y1="'+y(i)+'" y2="'+y(i)+'" stroke="#e0e8f2" stroke-dasharray="3 4"/><text x="34" y="'+(y(i)+4)+'" text-anchor="end" font-size="11" fill="#697b94">'+i+'</text>';
    let b=low+(high-low)*i/4;
    marks+='<text x="'+x(b)+'" y="173" text-anchor="middle" font-size="11" fill="#697b94">'+b.toFixed(1)+'</text>';
  }
  marks+=items.map(i=>'<circle cx="'+x(i.b)+'" cy="'+y(i.a)+'" r="5" fill="#3478e6" fill-opacity=".75" stroke="#fff"><title>Câu #'+i.id+' · a '+i.a.toFixed(2)+' · b '+i.b.toFixed(2)+'</title></circle>').join('');
  return '<div class="chart-wrap"><svg viewBox="0 0 470 193" role="img" aria-label="Độ phân biệt theo độ khó">'+marks+'<text x="246" y="190" text-anchor="middle" font-size="11" fill="#697b94">Độ khó b</text><text x="44" y="14" font-size="11" fill="#697b94">Độ phân biệt a</text></svg></div>';
}

function irtPlot(item) {
  const x=t=>43+(t+3)/6*410, y=p=>172-p*145;
  let grid='',pLine='',iLine='';
  for(let i=0;i<=4;i++){
    let p=i/4;
    grid+='<line x1="43" y1="'+y(p)+'" x2="453" y2="'+y(p)+'" stroke="#e0e8f2" stroke-dasharray="3 4"/><text x="34" y="'+(y(p)+4)+'" text-anchor="end" font-size="11" fill="#697b94">'+p.toFixed(2)+'</text>';
  }
  for(let t=-3;t<=3;t++) grid+='<text x="'+x(t)+'" y="194" text-anchor="middle" font-size="11" fill="#697b94">'+t+'</text>';
  for(let i=0;i<=100;i++){
    let t=-3+i*6/100, p=1/(1+Math.exp(-item.a*(t-item.b))), info=4*p*(1-p);
    pLine+=(i?'L':'M')+x(t).toFixed(2)+' '+y(p).toFixed(2)+' ';
    iLine+=(i?'L':'M')+x(t).toFixed(2)+' '+y(info).toFixed(2)+' ';
  }
  return '<div class="chart-wrap"><svg viewBox="0 0 470 215" role="img" aria-label="Đường đặc trưng và thông tin chuẩn hóa">'+grid+
    '<path d="'+pLine+'" fill="none" stroke="#2769da" stroke-width="2.8"/><path d="'+iLine+'" fill="none" stroke="#d88924" stroke-width="2.8"/><text x="248" y="211" text-anchor="middle" font-size="11" fill="#697b94">Năng lực θ</text></svg></div>';
}
function analysisPage() {
  const fit=state.exam?.analysis;
  let result='';
  if(fit){
    const qmap=new Map(state.exam.result.versions[0].questions.map(q=>[q.id,q]));
    result='<section class="card">'+cardHead('Tham số câu hỏi',fit.n+' thí sinh · '+fit.m+' câu · '+fit.iterations+' vòng EM · '+(fit.converged?'Đã hội tụ':'Đạt giới hạn vòng lặp'))+
      '<div class="table-wrap"><table><thead><tr><th>Câu</th><th>Nội dung</th><th>Tỷ lệ đúng</th><th>a</th><th>b</th><th></th></tr></thead><tbody>'+
      fit.items.map((v,i)=>'<tr><td>#'+v.id+'</td><td class="question-text">'+esc(qmap.get(v.id)?.question||'')+'</td><td>'+((v.rate)*100).toFixed(1)+'%</td><td>'+v.a.toFixed(3)+'</td><td>'+v.b.toFixed(3)+'</td><td><button class="text-btn" data-plot="'+i+'">Xem</button></td></tr>').join('')+'</tbody></table></div></section>'+
      '<section class="card">'+cardHead('Độ khó và độ phân biệt','Mỗi điểm biểu diễn một câu hỏi.')+itemPlot(fit.items)+'</section>'+
      '<section class="card">'+cardHead('Đường cong câu hỏi','Thông tin được chuẩn hóa theo a²/4.')+
      field('Chọn câu hỏi','<select id="plot-item">'+fit.items.map((v,i)=>'<option value="'+i+'">Câu #'+v.id+'</option>').join('')+'</select>')+
      '<div class="plot-caption"><span style="color:#2769da">● Xác suất đúng</span><span style="color:#b7751d">● Thông tin chuẩn hóa</span></div><div id="irt-plot">'+irtPlot(fit.items[0])+'</div></section>'+
      '<section class="card">'+cardHead('Năng lực thí sinh','Ước lượng EAP và cực đại hợp lý với tham số câu đã cố định.')+
      field('Thứ tự thí sinh','<input id="ability-index" type="number" min="1" max="'+fit.n+'" value="1">')+
      '<div class="actions">'+btn('Ước lượng θ','ability','target',true)+'</div><div id="ability-result" style="margin-top:12px"></div></section>';
  }
  return examPage('Phân tích IRT','Ước lượng độ phân biệt và độ khó bằng mô hình IRT 2PL.',
    '<section class="card">'+cardHead('Dữ liệu phân tích','Dùng kết quả CSV đã chấm hoặc tạo dữ liệu mô phỏng mới.')+
    '<div class="form-grid">'+field('Số thí sinh mô phỏng','<input id="sim-n" type="number" min="2" max="5000" value="200">')+
    field('Hạt giống','<input id="sim-seed" type="number" value="42">')+'</div>'+
    '<div class="actions">'+btn('Mô phỏng','simulate','users')+btn('Ước lượng EM','fit','chart',true)+'</div>'+
    '<p class="hint" style="margin-top:10px">Mô phỏng thay thế dữ liệu dùng cho phân tích của kỳ thi đang chọn.</p></section>'+result);
}
function historyPage() {
  return head('Lịch sử kỳ thi','Mở lại các kỳ thi và kết quả đã lưu.')+
    '<section class="card">'+cardHead('Tất cả kỳ thi',fmt(state.overview.all.length)+' kỳ thi')+
    '<div class="filter-bar"><input id="history-search" placeholder="Tìm tên kỳ thi…"></div><div id="history-table">'+recentTable(state.overview.all)+'</div></section>';
}
const pages={overview:overviewPage,bank:bankPage,create:createPage,codes:codesPage,room:roomPage,pdf:pdfPage,grade:gradePage,analysis:analysisPage,history:historyPage};
function currentRoute() {
  let route=location.hash.slice(1);
  return Object.hasOwn(pages,route)?route:'overview';
}
async function refresh() {
  const token=++state.token;
  state.page=currentRoute();
  navigation();
  $('sidebar').classList.remove('open');
  try {
    const overview=await get('/overview');
    if(token!==state.token) return;
    state.overview=overview;
    if(!overview.all.some(e=>e.id===state.selected)) state.selected=overview.all[0]?.id||null;
    if(state.selected && ['codes','room','pdf','grade','analysis'].includes(state.page)) {
      const exam=await get('/exams/'+state.selected);
      if(token!==state.token) return;
      state.exam=exam;
    } else state.exam=null;
    $('content').innerHTML=pages[state.page]();
    if(state.page==='bank') await loadBank();
  } catch(e) {
    if(token===state.token) {
      $('content').innerHTML='<div class="notice error">Không thể tải dữ liệu. Hãy kiểm tra máy chủ và tải lại trang.</div>';
      toast(e.message,true);
    }
  }
}
function go(page) {
  if(currentRoute()===page) refresh();
  else location.hash=page;
}
function download(name,text,type='text/csv;charset=utf-8') {
  const url=URL.createObjectURL(new Blob(['\ufeff',text],{type}));
  const a=document.createElement('a'); a.href=url;a.download=name;a.click();
  setTimeout(()=>URL.revokeObjectURL(url),1000);
}
function mathResult(m) {
  return '<div class="notice" style="margin-top:14px">Số mất thứ tự Dq = '+esc(m.derangements)+
    '<br>Thể tích quả cầu = '+esc(m.bounds.ball)+'<br>Cận dưới = '+esc(m.bounds.lower)+' · Cận trên = '+esc(m.bounds.upper)+
    '<br>Mẫu mất thứ tự: '+m.sample.map(x=>x+1).join(', ')+'</div>'+
    '<div class="table-wrap" style="margin-top:12px"><table class="distance-table"><caption>Hình vuông Latin</caption><tbody>'+
    m.latin.map(row=>'<tr>'+row.map(v=>'<td>'+v+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>';
}
document.addEventListener('click', event=>{
  const el=event.target.closest('button, [data-go]');
  if(!el) return;
  if(el.dataset.go){go(el.dataset.go);return}
  if(el.dataset.open){state.selected=Number(el.dataset.open);go('codes');return}
  if(el.dataset.page){state.bankPage+=Number(el.dataset.page);task(loadBank);return}
  if(el.dataset.edit){const q=state.bankItems.find(x=>x.id===Number(el.dataset.edit));if(q) questionModal(q);return}
  if(el.dataset.delete){
    if(confirm('Xóa câu hỏi này khỏi ngân hàng? Các đề đã tạo vẫn giữ bản chụp.'))
      task(async()=>{await send('/questions/'+el.dataset.delete,{},'DELETE');toast('Đã xóa câu hỏi.');await loadBank()},el);
    return;
  }
  if(el.dataset.plot!==undefined){
    $('plot-item').value=el.dataset.plot;$('irt-plot').innerHTML=irtPlot(state.exam.analysis.items[Number(el.dataset.plot)]);
    $('irt-plot').scrollIntoView({behavior:'smooth',block:'center'});return;
  }
  const a=el.dataset.action;
  if(!a) return;
  if(a==='go-create') return go('create');
  if(a==='add-question') return questionModal();
  if(a==='close-modal') return $('modal').close();
  task(async()=>{
    const id=state.selected;
    if(a==='sample'){
      $('csv-content').value=await (await api('/exams/'+id+'/sample')).text();toast('Đã tạo phiếu mẫu. Phiếu SV001 có đáp án đầy đủ.');
    } else if(a==='grade-run'){
      const out=await send('/exams/'+id+'/grade',{content:$('csv-content').value});
      await refresh();toast('Đã chấm '+out.grades.length+' phiếu.');
    } else if(a==='simulate'){
      const out=await send('/exams/'+id+'/simulate',{n:Number($('sim-n').value),seed:Number($('sim-seed').value)});
      await refresh();toast('Đã mô phỏng '+out.n+' thí sinh. Có thể ước lượng EM.');
    } else if(a==='fit'){
      toast('Đang ước lượng EM…');
      const out=await send('/exams/'+id+'/analyze');
      await refresh();toast('Đã phân tích '+out.m+' câu hỏi.');
    } else if(a==='ability'){
      const index=Number($('ability-index').value)-1;
      if(!Number.isInteger(index)||index<0||index>=state.exam.analysis.n) throw Error('Thứ tự thí sinh không hợp lệ.');
      const out=await get('/exams/'+id+'/ability/'+index);
      $('ability-result').innerHTML='<div class="notice">EAP: '+out.eap.toFixed(3)+' · MLE: '+(out.theta===null?esc(out.status):out.theta.toFixed(3)+' · '+esc(out.status))+'</div>';
    } else if(a==='pdf-paper'||a==='pdf-key'){
      let code=$('pdf-code').value;
      location.href='/api/exams/'+id+'/pdf?key='+(a==='pdf-key')+(code?'&code='+encodeURIComponent(code):'');
    } else if(a==='seat-csv'){
      download('examgen-phong-thi.csv','hang,cot,ma_de\n'+state.exam.room.seats.map(s=>[s.row,s.col,s.code].join(',')).join('\n'));
    }
  },el);
});
document.addEventListener('submit',event=>{
  const form=event.target, id=form.id;
  if(!['bank-filter','question-form','create-form','room-form','math-form'].includes(id)) return;
  event.preventDefault();
  const fd=new FormData(form), submit=event.submitter;
  task(async()=>{
    if(id==='bank-filter'){
      state.filters=Object.fromEntries(fd.entries());state.bankPage=1;await loadBank();
    } else if(id==='question-form'){
      let data={topic:fd.get('topic'),level:fd.get('level'),question:fd.get('question'),
        options:[0,1,2,3].map(i=>fd.get('option'+i)),correct:Number(fd.get('correct'))};
      await send('/questions'+(form.dataset.id?'/'+form.dataset.id:''),data,form.dataset.id?'PUT':'POST');
      $('modal').close();await loadBank();toast('Đã lưu câu hỏi.');
    } else if(id==='create-form'){
      let matrix=[...form.querySelectorAll('[data-topic]')].map(el=>({topic:el.dataset.topic,level:el.dataset.level,count:Number(el.value)}));
      const out=await send('/exams',{title:fd.get('title'),k:Number(fd.get('k')),d:Number(fd.get('d')),seed:Number(fd.get('seed')),matrix});
      state.selected=out.id;go('codes');toast('Đã tạo '+out.codes+' mã đề.');
    } else if(id==='room-form'){
      await send('/exams/'+state.selected+'/room',{rows:Number(fd.get('rows')),cols:Number(fd.get('cols')),blocked:parseBlocked(fd.get('blocked'))});
      await refresh();toast('Đã xếp ghế bằng DSATUR.');
    } else if(id==='math-form'){
      const result=await get('/math?'+new URLSearchParams(fd));
      $('math-result').innerHTML=mathResult(result);
    }
  },submit);
});
document.addEventListener('change',event=>{
  const el=event.target;
  if(el.id==='exam-picker'){state.selected=Number(el.value);refresh()}
  if(el.id==='plot-item') $('irt-plot').innerHTML=irtPlot(state.exam.analysis.items[Number(el.value)]);
  if(el.id==='csv-file'&&el.files[0]) task(async()=>{$('csv-content').value=await el.files[0].text()});
});
document.addEventListener('input',event=>{
  const el=event.target;
  if(el.matches('#create-form [data-topic]')) {
    const total=[...document.querySelectorAll('#create-form [data-topic]')].reduce((s,x)=>s+Number(x.value),0);
    $('matrix-total').textContent='Tổng cộng '+total+' câu';
  }
  if(el.id==='history-search'){
    const q=el.value.toLocaleLowerCase('vi');
    $('history-table').innerHTML=recentTable(state.overview.all.filter(e=>e.title.toLocaleLowerCase('vi').includes(q)));
  }
});
$('menu-toggle').innerHTML=icon('menu');
$('menu-toggle').onclick=()=>$('sidebar').classList.toggle('open');
$('crumb-arrow').innerHTML=icon('arrow');
window.addEventListener('hashchange',refresh);
refresh();
