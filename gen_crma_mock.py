#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني صفحة المحاكي (١٢٠ سؤالًا) لقسم CRMA."""
import os
import build as B

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://cia.itqan-ifrs.com'
SYL = ('https://www.theiia.org/globalassets/site/certifications/'
       'certification-in-risk-management-assurance/crma-syllabus.pdf')

BODY = '''
<div class="crumb"><span class="ar">إتقان CIA › CRMA › المحاكي</span><span class="en">Itqan CIA › CRMA › Mock exam</span></div>
<h1><span class="ar">محاكي امتحان CRMA — ١٢٠ سؤالًا</span><span class="en">CRMA mock exam — 120 questions</span></h1>
<p class="sub"><span class="ar">امتحان تدريبي كامل بالوقت: ١٢٠ سؤالًا موزعة على الأقسام الثلاثة بأوزان منهج IIA الرسمي (٢٤ / ٣٠ / ٦٦). تنقّل وعلامات مراجعة وخريطة أسئلة، ثم نتيجة إجمالية وتحليل بحسب المجال ومراجعة كل إجابة بشرحها.</span>
<span class="en">A full timed practice exam: 120 questions across the three sections at The IIA’s official syllabus weights (24 / 30 / 66). Navigation, review flags and a question map, then an overall score, a breakdown by domain and a full explained review.</span></p>
<div class="chips">
<a class="chip" href="crma.html"><span class="ar">قسم CRMA</span><span class="en">CRMA section</span></a>
<a class="chip" href="''' + SYL + '''" target="_blank" rel="noopener"><span class="ar">المخطط الرسمي</span><span class="en">Official outline</span></a>
</div>
<div id="mock" style="margin-top:14px"></div>
<p class="fine"><span class="ar">الأسئلة من تأليفنا. مدة المحاكي ١٥٠ دقيقة مطابقة لمدة الامتحان الرسمي، ودرجة النجاح والرسوم تُقرآن من صفحة الشهادة لدى IIA.</span>
<span class="en">The questions are ours. The simulator runs 150 minutes, matching the official exam length; the passing score and current fees are read from The IIA’s own page.</span></p>
<script src="assets/bank-crma.js"></script>
<script>
(function(){
  var META = {1:{q:24,min:0},2:{q:30,min:0},3:{q:66,min:0}};
  var TOTAL = 120, MINUTES = 150;
  var el = document.getElementById('mock');
  var bank = (window.BANK_CRMA || []).slice();
  var state = null, timer = null;
  function L(a, e){ return '<span class="ar">' + a + '</span><span class="en">' + e + '</span>'; }
  function esc(s){ return String(s).replace(/[&<>]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;'}[c]; }); }
  function txt(o){ return '<span class="ar">' + esc(o.ar) + '</span><span class="en">' + esc(o.en) + '</span>'; }
  function fmt(s){ var m = Math.floor(s/60), x = s%60; return (m<10?'0':'')+m+':'+(x<10?'0':'')+x; }

  function draw(){
    var picked = [], by = {};
    bank.forEach(function(q){ (by[q.p] = by[q.p] || []).push(q); });
    Object.keys(by).forEach(function(p){ by[p].sort(function(){ return Math.random()-0.5; }); });
    Object.keys(META).forEach(function(p){
      var want = META[p].q, pool = by[p] || [];
      for (var i = 0; i < want; i++){ picked.push(pool[i % pool.length]); }
    });
    picked.sort(function(){ return Math.random()-0.5; });
    return picked.slice(0, TOTAL).map(function(q){
      var idx = q.o.map(function(_, i){ return i; }).sort(function(){ return Math.random()-0.5; });
      return {q:q, opts:idx, pick:null, flag:false};
    });
  }

  function intro(){
    el.innerHTML = '<section class="sec"><h2>' + L('قبل ما تبدأ','Before you start') + '</h2>' +
      '<div class="ar"><ul><li>١٢٠ سؤالًا اختيار من متعدد، أربعة اختيارات وإجابة واحدة صحيحة.</li>' +
      '<li>الوقت ١٥٠ دقيقة، والعدّاد يعمل من لحظة البدء.</li>' +
      '<li>التوزيع على الأقسام: ٢٤ / ٣٠ / ٦٦ بحسب أوزان المنهج الرسمي.</li>' +
      '<li>تقدر تعلم أي سؤال للمراجعة وترجع له من خريطة الأسئلة.</li>' +
      '<li>التسليم يظهر النتيجة والتحليل بالمجال وشرح كل إجابة.</li></ul></div>' +
      '<div class="en"><ul><li>120 multiple-choice questions, four options and one correct answer.</li>' +
      '<li>150 minutes, with the clock running from the start.</li>' +
      '<li>Section split: 24 / 30 / 66 at the official syllabus weights.</li>' +
      '<li>You can flag any question and return to it from the question map.</li>' +
      '<li>Submitting shows the score, a breakdown by domain and the explanation for every answer.</li></ul></div>' +
      '<p style="margin-top:14px"><button class="chip" id="go" type="button">' + L('ابدأ الامتحان','Start the exam') + '</button></p></section>';
    document.getElementById('go').onclick = start;
  }

  function start(){
    var qs = draw();
    state = {qs:qs, i:0, left:MINUTES*60, done:false};
    timer = setInterval(function(){
      if (!state || state.done) return;
      state.left--;
      var t = document.getElementById('clock');
      if (t) t.textContent = fmt(Math.max(0, state.left));
      if (state.left <= 0){ clearInterval(timer); submit(true); }
    }, 1000);
    render();
  }

  function render(){
    var s = state, cur = s.qs[s.i], q = cur.q;
    var map = s.qs.map(function(x, i){
      var cls = 'chip' + (x.pick !== null ? ' on' : '') + (x.flag ? ' flag' : '');
      return '<button type="button" class="' + cls + '" data-j="' + i + '" style="min-width:38px">' + (i+1) + '</button>';
    }).join(' ');
    var opts = cur.opts.map(function(oi, k){
      var o = q.o[oi], sel = cur.pick === oi;
      return '<label style="display:block;margin:8px 0;padding:10px 12px;border:1px solid ' + (sel ? '#c9a227' : '#0b1a3322') + ';border-radius:10px;cursor:pointer">' +
        '<input type="radio" name="opt" value="' + oi + '"' + (sel ? ' checked' : '') + ' style="margin-inline-end:8px">' +
        '<b>' + 'ABCD'[k] + ')</b> ' + txt(o) + '</label>';
    }).join('');
    el.innerHTML = '<section class="sec"><div style="display:flex;gap:12px;flex-wrap:wrap;align-items:center;justify-content:space-between">' +
      '<div style="font-weight:800">' + L('سؤال','Question') + ' ' + (s.i+1) + ' / ' + s.qs.length + '</div>' +
      '<div style="font-weight:800">' + L('الوقت','Time') + ': <span id="clock">' + fmt(Math.max(0, s.left)) + '</span></div>' +
      '<div>' + L('المجال','Domain') + ': ' + txt(q.d) + '</div></div>' +
      '<div style="margin:16px 0;font-weight:700;line-height:1.9">' + txt(q.q) + '</div>' + opts +
      '<div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:16px">' +
      '<button class="chip" id="prev" type="button">' + L('السابق','Previous') + '</button>' +
      '<button class="chip" id="next" type="button">' + L('التالي','Next') + '</button>' +
      '<button class="chip" id="flag" type="button">' + L(cur.flag ? 'إزالة العلامة' : 'علّم للمراجعة', cur.flag ? 'Remove flag' : 'Flag for review') + '</button>' +
      '<button class="chip" id="sub" type="button">' + L('تسليم','Submit') + '</button></div>' +
      '<div style="margin-top:18px"><div style="font-weight:700;margin-bottom:6px">' + L('خريطة الأسئلة','Question map') + '</div>' + map + '</div></section>';
    document.getElementById('prev').onclick = function(){ if (s.i > 0){ s.i--; render(); } };
    document.getElementById('next').onclick = function(){ if (s.i < s.qs.length-1){ s.i++; render(); } };
    document.getElementById('flag').onclick = function(){ cur.flag = !cur.flag; render(); };
    document.getElementById('sub').onclick = function(){ submit(false); };
    Array.prototype.forEach.call(el.querySelectorAll('input[name=opt]'), function(inp){
      inp.onchange = function(){ cur.pick = parseInt(inp.value, 10); render(); };
    });
    Array.prototype.forEach.call(el.querySelectorAll('button[data-j]'), function(b){
      b.onclick = function(){ s.i = parseInt(b.getAttribute('data-j'), 10); render(); };
    });
  }

  function submit(auto){
    if (!state || state.done) return;
    var answered = state.qs.filter(function(x){ return x.pick !== null; }).length;
    if (!auto && answered < state.qs.length && !confirm('لم تجب على ' + (state.qs.length-answered) + ' سؤالًا. تسلّم؟')) return;
    state.done = true;
    clearInterval(timer);
    var by = {}, tot = 0;
    state.qs.forEach(function(x){
      var ok = x.pick === x.q.a;
      if (ok) tot++;
      var d = x.q.p;
      by[d] = by[d] || {ok:0, n:0}; by[d].n++; if (ok) by[d].ok++;
    });
    var rows = Object.keys(by).sort().map(function(d){
      var v = by[d], pct = Math.round(100*v.ok/v.n);
      return '<tr><td>' + txt(state.qs.find(function(x){ return x.q.p == d; }).q.d) + '</td><td>' + v.ok + ' / ' + v.n + '</td><td>' + pct + '%</td></tr>';
    }).join('');
    var review = state.qs.map(function(x, i){
      var q = x.q, ok = x.pick === q.a;
      var opts = q.o.map(function(o, k){ return '<div style="margin:4px 0">' + 'ABCD'[k] + ') ' + txt(o) + '</div>'; }).join('');
      return '<details style="margin:0 0 8px;background:rgba(0,0,0,.03);border-radius:10px;padding:10px 12px"' + (ok ? '' : ' open') + '>' +
        '<summary style="cursor:pointer;font-weight:700">' + (ok ? '✔' : '✘') + ' ' + (i+1) + '. ' + txt(q.q) + '</summary>' +
        '<div style="margin-top:8px;line-height:1.85">' + opts +
        '<div style="margin-top:8px;color:#0b6b4f;font-weight:800">' + L('الإجابة: ' + 'ABCD'[q.o.findIndex(function(o,i2){return i2===q.a;})], 'Answer: ' + 'ABCD'[q.a]) + '</div>' +
        '<div>' + txt(q.w) + '</div></div></details>';
    }).join('');
    var pct = Math.round(100*tot/state.qs.length);
    el.innerHTML = '<section class="sec"><h2>' + L('النتيجة','Result') + '</h2>' +
      '<div style="font-size:30px;font-weight:800;margin:6px 0">' + tot + ' / ' + state.qs.length + ' — ' + pct + '%</div>' +
      '<div class="tw"><table><thead><tr><th>' + L('المجال','Domain') + '</th><th>' + L('الصحيح','Correct') + '</th><th>' + L('النسبة','Rate') + '</th></tr></thead><tbody>' + rows + '</tbody></table></div>' +
      '<p style="margin-top:14px"><button class="chip" id="again" type="button">' + L('امتحان جديد','New exam') + '</button></p></section>' +
      '<section class="sec"><h2>' + L('مراجعة الإجابات','Review') + '</h2>' + review + '</section>';
    document.getElementById('again').onclick = function(){ intro(); };
    window.scrollTo(0, 0);
  }

  intro();
})();
</script>
'''


def main():
    html = B.page('محاكي امتحان CRMA — ١٢٠ سؤالًا | إتقان CIA',
                  'محاكي امتحان CRMA بالوقت: ١٢٠ سؤالًا على الأقسام الثلاثة بأوزان منهج IIA الرسمي، مع تحليل النتيجة وشرح كل إجابة.',
                  '%s/crma-mock.html' % SITE, BODY)
    open(os.path.join(ROOT, 'crma-mock.html'), 'w', encoding='utf-8').write(html)
    print('written crma-mock.html', len(html))


if __name__ == '__main__':
    main()
