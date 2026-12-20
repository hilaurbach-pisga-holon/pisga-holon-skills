# calibration.html: איך נראית כל רמה, לכיול בין מורים. Run from gen_lead.py (shared globals).
_C = load_mod(os.path.join(R, 'data', 'calib.py'))
CAL, PROTO = _C.CAL, _C.PROTOCOL
for _c in CORE:
    for _a in SK[_c]['ab']:
        assert _a['id'] in CAL, 'calibration: missing %s' % _a['id']

_secs = ''
for c in CORE:
    s = SK[c]; abs_ = ''
    for a in s['ab']:
        d = CAL[a['id']]; cards = ''
        for i, (see, why) in enumerate(d['lv']):
            cards += ('<li class="cal lv%d"><p class="cal-see">%s</p>'
                      '<div class="cal-ans"><p class="cal-lv">%s</p><p class="cal-rub">"%s"</p><p class="cal-why"><b>למה:</b> %s</p></div></li>') % (
                i + 1, E(see), LEVELS[i], E(a['lv'][i]), E(why))
        abs_ += ('<article class="cal-ab" id="cal-%s"><h3><span class="code">%s</span> %s</h3><p class="cal-sc"><b>המצב:</b> %s</p>'
                 '<ol class="cal-list">%s</ol><p class="cal-tell"><b>השאלה המכריעה:</b> %s</p>'
                 '<p class="small"><a href="%s#%s">היכולת בעמוד הפריט</a> · <a href="statements.html#st-%s">היגדים לתעודה</a></p></article>') % (
            a['id'], a['id'], E(a['n']), E(d['sc']), cards, E(d['tell']), fn(c), a['id'], a['id'])
    _secs += '<section class="wrap block cal-item" id="cal-%s" style="%s"><h2>%s</h2>%s</section>' % (c, CORESTY[c], E(s['n']), abs_)

_proto = ''.join('<li><b>%s</b><span>%s</span></li>' % (E(t), E(x)) for t, x in PROTO)
cal_body = (lead_hero('כיול בין מורים', 'איך נראית כל רמה',
    'דוגמאות מהכיתה לכל רמה, בשלוש מיומנויות הליבה של חולון. ארבעה תלמידים באותו מצב, כדי שכל הצוות יראה "מתפתח" ו"מיומן" באותה דרך.')
  + '<div style="%s"><section class="wrap block"><h2>איך מכיילים בישיבת צוות (35 דקות)</h2><ol class="steps cal-proto">%s</ol>'
    '<div class="cal-bar"><button type="button" class="btn" id="cal-hide" aria-pressed="false">הסתרת הרמות</button>'
    '<span class="muted small">מסתירים את הרמות, כל אחד מחליט לבד, ואז חושפים.</span>'
    '<button type="button" class="btn ghost" onclick="window.print()">הדפסה</button></div>'
    '<ul class="gl-toc">%s</ul></section></div>%s<div style="%s"><section class="wrap block">'
    '<p class="muted small">הדוגמאות בדויות, ונכתבו כדי להראות את ההבדל בין הרמות. השמות אינם של תלמידים אמיתיים.</p>%s</section></div>'
    '<script>(function(){var b=document.getElementById("cal-hide");b.addEventListener("click",function(){var on=document.body.classList.toggle("cal-hidden");'
    'b.setAttribute("aria-pressed",on);b.textContent=on?"חשיפת הרמות":"הסתרת הרמות";'
    'if(on){[].slice.call(document.querySelectorAll(".cal-list")).forEach(function(l){var it=[].slice.call(l.children);it.sort(function(){return Math.random()-.5;}).forEach(function(x){l.appendChild(x);});});}'
    'else{[].slice.call(document.querySelectorAll(".cal-list")).forEach(function(l){[].slice.call(l.children).sort(function(x,y){return x.className>y.className?1:-1;}).forEach(function(x){l.appendChild(x);});});}});'
    'document.querySelectorAll(".cal").forEach(function(c){c.addEventListener("click",function(){if(document.body.classList.contains("cal-hidden"))c.classList.toggle("shown");});});})();</script>'
  ) % (LEAD_STY, _proto, ''.join('<li><a href="#cal-%s">%s</a></li>' % (c, E(SK[c]['n'])) for c in CORE), _secs, LEAD_STY, LEAD_NOTE)
page('calibration.html', 'איך נראית כל רמה | מרכז הל"ה למיומנויות',
     'דוגמאות לכל רמה בשלוש מיומנויות הליבה של חולון, לכיול בין מורים: התנהלות חברתית, פתרון בעיות, מודעות חברתית.', cal_body)
LEAD_TOOLS.append(('calibration.html', 'איך נראית כל רמה', 'דוגמאות מהכיתה לכל רמה במיומנויות הליבה, ותהליך כיול של 35 דקות לצוות.'))
LEAD_PARTS['calib'] = '''
.cal-proto{grid-template-columns:repeat(5,1fr)}
.cal-proto li span{font-size:.92rem}
.cal-bar{display:flex;gap:1rem;align-items:center;flex-wrap:wrap;margin:1.2rem 0}
.cal-item>h2{border-bottom:4px solid var(--fam);padding-bottom:.3rem}
.cal-ab{border:1px solid var(--line);border-inline-start:6px solid var(--fam);border-radius:var(--radius);padding:1.1rem 1.3rem;margin:1rem 0;background:#fff;scroll-margin-top:140px}
.cal-ab h3{margin:0 0 .4rem;color:var(--navy)}
.cal-sc{background:var(--fam-l);border-radius:10px;padding:.6rem .9rem}
.cal-list{list-style:none;padding:0;margin:.8rem 0;display:grid;grid-template-columns:repeat(4,1fr);gap:.7rem}
.cal{background:var(--bg);border-top:4px solid var(--fam);border-radius:10px;padding:.7rem .85rem;display:flex;flex-direction:column;gap:.4rem}
.cal.lv1{border-top-color:#cfd0dc}.cal.lv2{border-top-color:color-mix(in srgb,var(--fam) 45%,#fff)}.cal.lv3{border-top-color:color-mix(in srgb,var(--fam) 75%,#fff)}.cal.lv4{background:var(--fam-l)}
.cal p{margin:0}.cal-n{font-weight:700;color:var(--navy);font-size:.88rem}.cal-see{font-size:.96rem}
.cal-ans{border-top:1px dashed var(--line);padding-top:.4rem;display:flex;flex-direction:column;gap:.25rem}
.cal-lv{font-weight:700;color:var(--fam-d)}.cal-rub{font-size:.85rem;color:var(--muted)}.cal-why{font-size:.9rem}
.cal-tell{background:#FFF7E8;border-radius:10px;padding:.6rem .9rem;margin:.4rem 0}
.cal-hidden .cal{cursor:pointer;border-top-color:#cfd0dc;background:var(--bg)}
.cal-hidden .cal .cal-ans{display:none}.cal-hidden .cal.shown .cal-ans{display:flex}
.cal-hidden .cal:not(.shown)::after{content:"לחיצה לחשיפת הרמה";font-size:.8rem;color:var(--muted);margin-top:auto}
.cal-hidden .cal-tell{display:none}
@media (max-width:980px){.cal-list{grid-template-columns:1fr 1fr}.cal-proto{grid-template-columns:1fr 1fr}}
@media (max-width:620px){.cal-list,.cal-proto{grid-template-columns:1fr}}
@media print{.cal-bar,.gl-toc{display:none}.cal-ab{break-inside:avoid}}
'''
