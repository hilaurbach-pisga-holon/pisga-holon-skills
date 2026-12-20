# statements.html: בנק היגדים ל"תעודה מדברת". Run from gen_lead.py (shared globals).
STB = {}
for _i in range(1, 5):
    STB.update(load_mod(os.path.join(R, 'data', 'statements_%d.py' % _i)).ST)
_miss = [a for a in AB if a not in STB]
assert not _miss, 'statement bank: missing %s' % _miss

def statement(aid, i):
    """Full statement for ability aid at level index i (0..3)."""
    k = STB[aid][0].split('|')[i]; n = STB[aid][1].split('|')[i]
    t = 'כבר עכשיו: %s. הצעד הבא שלך: %s.' % (k, n)
    tr = AB[aid].get('tr') or []
    if i < 3 and i < len(tr) and tr[i]:
        t += ' נתרגל יחד: %s.' % tr[i].rstrip('.')
    return t

def bold_labels(h):
    for l in ('כבר עכשיו:', 'הצעד הבא שלך:', 'נתרגל יחד:'): h = h.replace(l, '<b>%s</b>' % l)
    return h

_st_items = [SK[c] for c in CORE] + [s for s in ITEMS if s['id'] not in CORE]
_secs = ''; _opts = ''
for s in _st_items:
    is_core = s['id'] in CORE
    _opts += '<option value="%s">%s%s</option>' % (s['id'], E(s['n']), ' (ליבה)' if is_core else '')
    abs_ = ''
    for a in s['ab']:
        rows = ''
        for i in range(4):
            rows += ('<li class="stm lv%d"><p class="stm-lv">%s</p><p class="stm-t">%s</p>'
                     '<p class="stm-me muted">בקול התלמיד: %s</p><button type="button" class="stm-copy">העתקה</button></li>') % (
                i + 1, LEVELS[i], bold_labels(E(statement(a['id'], i))), E(a['lv'][i]))
        abs_ += ('<div class="stm-ab" id="st-%s"><h3><span class="code">%s</span> %s</h3><ol class="stm-list">%s</ol></div>') % (
            a['id'], a['id'], E(a['n']), rows)
    _secs += ('<details class="stm-item" id="st-%s" data-id="%s" style="%s"%s><summary><b>%s</b> <span class="muted">· %d %s%s</span></summary>'
              '<p class="small"><a href="%s">לעמוד %s</a> · <a href="%s">כלי ההערכה להדפסה</a></p>%s</details>') % (
        s['id'], s['id'], item_sty(s), ' open' if is_core else '', E(s['n']), len(s['ab']), unit(s), ' · ליבה בחולון' if is_core else '',
        fn(s['id']), E(s['n']), kitfn(s['id']), abs_)

_ex = AB['S11.1']
st_body = (lead_hero('הערכה מעצבת', 'בנק היגדים ל"תעודה מדברת"',
    'דיווח בשפת הצעדים שהתלמיד רכש. לכל אחת מ-200 היכולות, היגד לכל רמה, שבנוי כך שיקדם למידה: מה התלמיד כבר עושה, ומה הצעד הבא שלו. לא רק ציון של מצב.')
  + '<div style="%s"><section class="wrap block"><h2>איך בנוי היגד</h2><ol class="steps three">'
    '<li><b>כבר עכשיו</b><span>מה התלמיד כבר עושה ביכולת הזו, לפי הרמה שזיהיתם בתצפית ובהערכה העצמית.</span></li>'
    '<li><b>הצעד הבא שלך</b><span>צעד אחד קטן ומדיד לרמה הבאה. לא רשימה, צעד אחד.</span></li>'
    '<li><b>נתרגל יחד</b><span>מה נעשה בכיתה כדי לעשות את הצעד. לכל צעד יש גם פעילות מוכנה באתר.</span></li></ol>'
    '<div class="kd stm-ex"><p><b>דוגמה, ניהול קונפליקטים (S11.1), רמת מתפתח:</b></p><p>%s</p></div>'
    '<h2>כמה כללים</h2><ul class="stm-rules">'
    '<li><b>מעט יכולות, לעומק.</b> בתעודה כותבים על יכולת אחת או שתיים מכל מיומנות ליבה, לא על כולן.</li>'
    '<li><b>על סמך עדויות.</b> בוחרים רמה לפי תצפית, תוצר והערכה עצמית, לא לפי תחושה. <a href="glossary.html#formative">מה זו הערכה מעצבת?</a></li>'
    '<li><b>מתאימים את ההיגד לתלמיד.</b> ההיגדים כתובים בלשון שמתאימה לתלמיד ולתלמידה. מוסיפים דוגמה אחת מהכיתה, וההיגד נשמע אישי.</li>'
    '<li><b>חוזרים לצעד.</b> בתעודה הבאה בודקים אם הצעד נעשה, וכותבים את הצעד שאחריו.</li></ul>'
    '<p class="muted small">"בקול התלמיד" הוא הניסוח מכרטיס ההערכה העצמית. אפשר להשוות אותו לבחירה של התלמיד בכרטיס.</p></section>'
    '<section class="wrap block"><h2>ההיגדים</h2><div class="find stm-find"><label for="stq">חיפוש מיומנות או יכולת</label>'
    '<input id="stq" type="search" placeholder="למשל: קונפליקט, עבודת צוות, הקשבה" autocomplete="off"><p id="stn" class="muted" aria-live="polite"></p></div>'
    '<p class="small"><button type="button" class="btn ghost" id="st-open">פתיחת הכול</button> <button type="button" class="btn ghost" id="st-close">סגירת הכול</button></p>'
    '%s</section><section class="wrap block">%s</section></div>'
    '<script>(function(){'
    'document.querySelectorAll(".stm-copy").forEach(function(b){b.addEventListener("click",function(){var t=b.parentNode.querySelector(".stm-t").textContent;'
    'function ok(){b.textContent="הועתק";setTimeout(function(){b.textContent="העתקה";},1500);}'
    'try{navigator.clipboard.writeText(t).then(ok,function(){fb(t);ok();});}catch(e){fb(t);ok();}});});'
    'function fb(t){var a=document.createElement("textarea");a.value=t;document.body.appendChild(a);a.select();try{document.execCommand("copy");}catch(e){}a.remove();}'
    'var its=[].slice.call(document.querySelectorAll(".stm-item")),q=document.getElementById("stq"),n=document.getElementById("stn");'
    'document.getElementById("st-open").onclick=function(){its.forEach(function(d){d.open=true;});};'
    'document.getElementById("st-close").onclick=function(){its.forEach(function(d){d.open=false;});};'
    'q.addEventListener("input",function(){var w=q.value.trim(),k=0;its.forEach(function(d){var abs=[].slice.call(d.querySelectorAll(".stm-ab")),any=false;'
    'abs.forEach(function(a){var ok=!w||a.textContent.indexOf(w)>-1||d.querySelector("summary").textContent.indexOf(w)>-1;a.hidden=!ok;if(ok)any=true;});'
    'd.hidden=!any;if(any){k++;if(w)d.open=true;}});n.textContent=w?(k?k+" פריטים נמצאו":"לא נמצא. נסו מילה אחרת."):"";});'
    'var h=location.hash.slice(1);if(h){var el=document.getElementById(h);if(el){var d=el.closest("details");if(d)d.open=true;setTimeout(function(){el.scrollIntoView();},50);}}'
    '})();</script>') % (LEAD_STY, bold_labels(E(statement('S11.1', 1))), _secs, LEAD_NOTE)
page('statements.html', 'בנק היגדים לתעודה מדברת | מרכז הל"ה למיומנויות',
     'בנק היגדים ל"תעודה מדברת": לכל יכולת היגד לכל רמה, עם מה התלמיד כבר עושה ומה הצעד הבא שלו.', st_body)
LEAD_TOOLS.append(('statements.html', 'בנק היגדים לתעודה מדברת', '800 היגדים: לכל יכולת ולכל רמה, מה התלמיד כבר עושה ומה הצעד הבא שלו.'))
LEAD_PARTS['statements'] = '''
.stm-ex{margin:1rem 0;background:#FDEBE8;border-color:#f6c9c1}
.stm-rules{padding-inline-start:1.2rem}.stm-rules li{margin:.35rem 0}
.stm-item{border:1px solid var(--line);border-inline-start:6px solid var(--fam);border-radius:var(--radius);padding:.6rem 1.2rem;margin:.7rem 0;background:#fff;scroll-margin-top:140px}
.stm-item summary{cursor:pointer;font-size:1.15rem;color:var(--navy);padding:.3rem 0}
.stm-ab{margin:1rem 0 1.4rem;scroll-margin-top:140px}.stm-ab h3{margin:.2rem 0 .5rem;color:var(--navy);font-size:1.05rem}
.stm-list{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(4,1fr);gap:.6rem}
.stm{background:var(--bg);border-top:4px solid var(--fam);border-radius:10px;padding:.7rem .8rem;display:flex;flex-direction:column;gap:.35rem}
.stm.lv1{border-top-color:#cfd0dc}.stm.lv2{border-top-color:color-mix(in srgb,var(--fam) 45%,#fff)}.stm.lv3{border-top-color:color-mix(in srgb,var(--fam) 75%,#fff)}.stm.lv4{background:var(--fam-l)}
.stm p{margin:0}.stm-lv{font-weight:700;color:var(--fam-d);font-size:.92rem}.stm-t{font-size:.95rem}.stm-me{font-size:.82rem}
.stm-copy{align-self:flex-start;margin-top:auto;font:inherit;font-size:.82rem;font-weight:700;color:var(--fam-d);background:#fff;border:1px solid var(--fam);border-radius:8px;padding:.15rem .6rem;cursor:pointer}
.stm-copy:hover{background:var(--fam);color:#fff}
@media (max-width:980px){.stm-list{grid-template-columns:1fr 1fr}}
@media (max-width:620px){.stm-list{grid-template-columns:1fr}}
@media print{.stm-copy,.stm-find,#st-open,#st-close{display:none}.stm-item{break-inside:auto}.stm{break-inside:avoid}}
'''
