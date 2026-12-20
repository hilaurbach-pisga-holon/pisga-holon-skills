# bagrut.html: מענה לעל-יסודי, מיפוי מיומנויות הליבה לרכיבי ההערכה הבית-ספרית בבגרות. Run from gen_lead.py.
_B = load_mod(os.path.join(R, 'data', 'bagrut.py'))
for _c in CORE:
    for _a in SK[_c]['ab']:
        assert _a['id'] in _B.MAP, 'bagrut: missing %s' % _a['id']

def _dots(n):
    return '<span class="bg-dot" title="%s">%s</span>' % ('מתאים מאוד' if n == 2 else 'אפשרי', '●●' if n == 2 else '●')

_frames = ''
for name, rows in _B.FRAMES:
    _frames += '<div class="bg-frame"><h3>%s</h3><table class="bg-t"><tbody>%s</tbody></table></div>' % (
        E(name), ''.join('<tr><th scope="row">%s</th><td class="bg-pc">%s</td><td>%s</td></tr>' % (E(a), E(b), E(c)) for a, b, c in rows))
_comps = ''.join('<div class="kd bg-comp" id="bg-%s"><h3>%s</h3><p>%s</p><p class="bg-tip"><b>למיומנויות:</b> %s</p></div>' % (
    c['id'], E(c['n']), E(c['d']), E(c['tip'])) for c in _B.COMPONENTS)
_rows = ''
for c in CORE:
    s = SK[c]
    _rows += '<tr class="bg-sk" style="%s"><th colspan="5" scope="colgroup"><a href="%s">%s</a></th></tr>' % (CORESTY[c], fn(c), E(s['n']))
    for a in s['ab']:
        m = _B.MAP[a['id']]
        _rows += ('<tr style="%s"><th scope="row"><span class="code">%s</span> %s</th><td class="bg-c">%s</td><td class="bg-c">%s</td><td>%s</td><td>%s '
                  '<a class="small" href="statements.html#st-%s">היגדים</a></td></tr>') % (
            CORESTY[c], a['id'], E(a['n']), _dots(m['tasks']), _dots(m['alt']), E(m['where']), E(m['evidence']), a['id'])
_models = ''.join('<li><b>%s</b><span>%s</span></li>' % (E(n), ' · '.join('<a href="%s#%s">%s</a>' % (fn(x.split('.')[0]), x, E(AB[x]['n'])) for x in xs))
                  for n, xs in _B.MODELS)
_src = ''.join('<li><a href="%s" target="_blank" rel="noopener">%s</a></li>' % (E(u), E(t)) for t, u in _B.SOURCES)

bg_body = (lead_hero('מענה לעל-יסודי', 'מיומנויות הליבה בבגרות',
    'איפה התנהלות חברתית, פתרון בעיות ומודעות חברתית פוגשות את רכיבי ההערכה הבית-ספרית בבגרות, ומה אפשר לאסוף בדרך כעדות להערכה מעצבת.')
  + '<div style="%s"><section class="wrap block"><h2>מה נבנה בבית הספר</h2><p>במקצועות הרוח, החברה והמורשת (תנ"ך, היסטוריה, אזרחות, ספרות, מחשבת ישראל ומורשות) יש שני מתווים:</p>'
    '<div class="bg-frames">%s</div><p>%s</p><p class="muted small">נבדק באתרי משרד החינוך ב%s. הפרטים משתנים לפי מקצוע ומגזר: לפני תכנון, בודקים בחוזר המפמ"ר של המקצוע.</p></section>'
    '<section class="wrap block"><h2>שני הרכיבים הבית-ספריים</h2><div class="bg-comps">%s</div></section>'
    '<section class="wrap block"><h2>המיפוי: יכולות הליבה ורכיבי ההערכה</h2>'
    '<p class="small">●● מתאים מאוד · ● אפשרי. היעד המוצע לי׳–י״ב בכל היכולות: <b>מוביל</b>.</p>'
    '<div class="bg-scroll"><table class="bg-map"><thead><tr><th scope="col">יכולת</th><th scope="col">משימות מבוקרות</th><th scope="col">הערכה חלופית</th>'
    '<th scope="col">איפה זה מופיע</th><th scope="col">מה אוספים כעדות</th></tr></thead><tbody>%s</tbody></table></div></section>'
    '<section class="wrap block"><h2>לפי דגם המשימה</h2><p>בוחרים דגם, ומקבלים את יכולות הליבה שהוא מפעיל בלי להוסיף שעות.</p><ul class="bg-models">%s</ul></section>'
    '<section class="wrap block"><h2>איך מחברים להערכה מעצבת</h2><ol class="steps">'
    '<li><b>היכרות</b><span>בוחרים יכולת ליבה אחת למשימה ומציגים לתלמידים את ארבע הרמות.</span></li>'
    '<li><b>תכנון</b><span>התלמיד מסמן בכרטיס ההערכה העצמית איפה הוא, והמורה מוסיף תצפית.</span></li>'
    '<li><b>טיוטה</b><span>משוב קצר: מה כבר עושה, ומה הצעד הבא. ההיגד מוכן בבנק ההיגדים.</span></li>'
    '<li><b>הגשה סופית</b><span>מתעדים רמה ובוחרים את הצעד הבא למשימה הבאה או לתעודה.</span></li></ol>'
    '<p class="muted small">הרמות לא נכנסות לציון הבגרות. הן נותנות לצוות שפה אחת למיומנויות שהמשימות כבר דורשות. הציון נקבע לפי המחוון של המקצוע.</p></section>'
    '<section class="wrap block"><h2>מקורות</h2><ul>%s</ul>%s</section></div>'
  ) % (LEAD_STY, _frames, E(_B.FRAME_NOTE), E(_B.CHECKED), _comps, _rows, _models, _src, LEAD_NOTE)
page('bagrut.html', 'מיומנויות הליבה בבגרות | מרכז הל"ה למיומנויות',
     'מענה לעל-יסודי: מיפוי התנהלות חברתית, פתרון בעיות ומודעות חברתית למשימות הביצוע המבוקרות ולהערכה החלופית בבגרות.', bg_body)
LEAD_TOOLS.append(('bagrut.html', 'מיומנויות הליבה בבגרות', 'לעל-יסודי: איפה מיומנויות הליבה פוגשות את המשימות המבוקרות ואת ההערכה החלופית.'))
LEAD_PARTS['bagrut'] = '''
.bg-frames,.bg-comps{display:grid;grid-template-columns:1fr 1fr;gap:1rem;margin:1rem 0}
.bg-frame{border:1px solid var(--line);border-radius:var(--radius);padding:1rem 1.2rem;background:#fff}.bg-frame h3{margin:0 0 .5rem;color:var(--navy)}
.bg-t{border-collapse:collapse;width:100%}.bg-t th,.bg-t td{text-align:start;padding:.4rem .5rem;border-top:1px solid var(--line);vertical-align:top}
.bg-pc{font-weight:700;color:var(--navy);white-space:nowrap}
.bg-comp h3{margin:0 0 .3rem;color:var(--navy)}.bg-comp p{margin:.3rem 0}.bg-tip{background:#fff;border-radius:10px;padding:.5rem .7rem}
.bg-scroll{overflow-x:auto}
.bg-map{border-collapse:collapse;width:100%;min-width:760px;font-size:.95rem}
.bg-map th,.bg-map td{text-align:start;padding:.55rem .6rem;border-bottom:1px solid var(--line);vertical-align:top}
.bg-map thead th{background:var(--navy);color:#fff;font-weight:700}
.bg-map tbody th{font-weight:700;color:var(--navy);border-inline-start:5px solid var(--fam);min-width:11rem}
.bg-sk th{background:var(--fam-l);font-size:1.05rem}.bg-sk a{color:var(--fam-d)}
.bg-c{text-align:center!important;white-space:nowrap}.bg-dot{color:var(--fam-d);letter-spacing:.1em}
.bg-models{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:.8rem}
.bg-models li{background:var(--bg);border-radius:var(--radius);padding:.8rem 1rem;display:flex;flex-direction:column;gap:.3rem}
.bg-models b{color:var(--navy)}
@media (max-width:820px){.bg-frames,.bg-comps{grid-template-columns:1fr}}
'''
