# staff.html + staff-<id>.html + print-staff-<id>.html: ערכת ישיבת צוות של 45 דקות לכל מיומנות ליבה. Run from gen_lead.py.
_S = load_mod(os.path.join(R, 'data', 'staff.py'))
_CALD = load_mod(os.path.join(R, 'data', 'calib.py')).CAL
assert sum(m for _, m in _S.AGENDA) == 45, 'staff meeting must be 45 minutes'
_XBYN = {(x['ab'], x['n']): x for x in XA}

def _staff_parts(c):
    k = _S.KITS[c]; s = SK[c]
    x = _XBYN[(k['act_ab'], k['act'])]
    cal_ab = AB[k['cal']]; cal = _CALD[k['cal']]
    t = [m for _, m in _S.AGENDA]
    steps = [
        ('פתיחה: למה %s' % s['n'], t[0],
         '<p class="say">"%s"</p><p>שואלים את הצוות: <b>%s</b> שומעים שתיים-שלוש תשובות קצרות.</p>'
         '<p>מזכירים את השפה מהמליאה: <b>רמה</b> היא איפה התלמיד נמצא, ו<b>צעד</b> הוא איך הוא מתקדם לרמה הבאה. היום נבחר צעד אחד.</p>' % (E(k['why']), E(k['open_q']))),
        ('חווים: "%s"' % x['n'], t[1],
         '<p>%s</p><p>מנהלים את הפעילות לפי <a href="print-%s.html">הדף למורה</a> (%s, צעד %s). המורים משתתפים בה כמו תלמידים.</p>'
         '<p>שאלות לשיחה אחרי הפעילות:</p><ul>%s</ul>' % (E(k['act_frame']), x['id'], E(AB[x['ab']]['n']), trans(x['st']), ''.join('<li>%s</li>' % E(q) for q in k['debrief']))),
        ('מכיילים: איך נראית כל רמה ב%s' % cal_ab['n'], t[2],
         '<p>מחלקים את דף הכיול (בערכה להדפסה): המצב וארבעה תיאורים, בלי הרמות.</p>'
         '<ol><li>כל מורה מסמן לבד ליד כל תיאור את הרמה (3 דקות).</li><li>חושפים יחד, ובכל מקום שבו לא הסכמנו כל אחד אומר על מה הסתכל (5 דקות).</li>'
         '<li>קוראים את השאלה המכריעה: <b>%s</b> (2 דקות).</li></ol><p>אפשר גם על המסך: <a href="calibration.html#cal-%s">הדוגמאות באתר</a>, עם הכפתור "הסתרת הרמות".</p>' % (E(cal['tell']), cal_ab['id'])),
        ('בוחרים צעד', t[3],
         '<p>בצוותי שכבה או מקצוע. כל צוות ממלא את <b>דף תכנון הצעד</b>:</p><ol>'
         '<li><b>יכולת אחת</b> מתוך %s: %s.</li>'
         '<li><b>איפה רוב הכיתה</b> עכשיו: מתחיל, מתפתח, מיומן או מוביל. אם לא ברור, זה הצעד הראשון: כרטיס הערכה עצמית בשיעור הקרוב.</li>'
         '<li><b>הצעד</b> לרמה הבאה, והפעילות המוכנה לצעד הזה בעמוד <a href="%s">%s</a>.</li>'
         '<li><b>מתי</b>: שלוש פעמים בשלושת השבועות הקרובים, בשיעורים רגילים.</li>'
         '<li><b>איזו עדות נביא</b>: דוגמה אחת מתלמיד, בכתב או מתצפית.</li></ol>' % (E(s['n']), ' · '.join(E(a['n']) for a in s['ab']), fn(c), E(s['n']))),
        ('סוגרים', t[4],
         '<p>כל צוות אומר את הצעד שלו במשפט אחד: "בכיתה ___ נעשה את הצעד מ___ ל___ ב___".</p>'
         '<p>בישיבה הבאה: 10 דקות להשוואת העדויות שהבאנו, באותה דרך כמו בכיול. לתעודה: <a href="statements.html#st-%s">היגדים לתעודה מדברת</a>.</p>' % c),
    ]
    mats = ['דף תכנון הצעד, אחד לכל צוות (בערכה להדפסה)', 'דף הכיול, אחד לכל מורה (בערכה להדפסה)',
            'הדף למורה של הפעילות "%s"' % x['n'], 'חומרים לפעילות: %s' % x['mat'].rstrip('.')]
    return k, s, x, cal_ab, cal, steps, mats

_cards = ''
for c in CORE:
    k, s, x, cal_ab, cal, steps, mats = _staff_parts(c)
    sty = CORESTY[c]
    timeline = ''.join('<li><span class="sf-min">%d דק\'</span><b>%s</b></li>' % (m, E(n)) for n, m, _ in steps)
    body_steps = ''.join('<section class="sf-step"><h3><span class="sf-min">%d דק\'</span> %s</h3>%s</section>' % (m, E(n), h) for n, m, h in steps)
    body = (('<section class="fam-hero" style="%s"><div class="wrap"><p class="crumbs"><a href="lead.html">למנהלים ולצוותים</a> › <a href="staff.html">ישיבות צוות</a> › %s</p>'
             '<p class="eyebrow">ערכת ישיבת צוות · 45 דקות</p><h1>%s</h1><p class="lead">ישיבה שהמנהל או המנהלת מעבירים בעצמם: חווים פעילות, מכיילים את הרמות, וכל צוות יוצא עם צעד אחד לשלושה שבועות.</p>'
             '<p class="cta-row"><a class="btn" href="print-staff-%s.html">ערכה להדפסה</a></p></div></section>'
             '<div style="%s"><section class="wrap block sf-top"><div><h2>סדר המפגש</h2><ol class="sf-time">%s</ol></div>'
             '<aside class="kd"><h2>מה מכינים</h2><ul>%s</ul><p class="small">אין צורך בהכנה מוקדמת של המורים.</p></aside></section>'
             '<section class="wrap block">%s</section><section class="wrap block">%s</section></div>') % (
        sty, E(s['n']), E(s['n']), c.lower(), sty, timeline, ''.join('<li>%s</li>' % E(mt) for mt in mats), body_steps, LEAD_NOTE))
    page('staff-%s.html' % c.lower(), 'ישיבת צוות: %s | מרכז הל"ה למיומנויות' % s['n'],
         'ערכת ישיבת צוות של 45 דקות על %s, שהמנהל מעביר בעצמו.' % s['n'], body)
    _cards += '<li><a class="core-card" href="staff-%s.html" style="%s"><b>%s</b><span>חווים: "%s". מכיילים: %s.</span><span class="count">45 דקות · ערכה להדפסה</span></a></li>' % (
        c.lower(), sty, E(s['n']), E(x['n']), E(cal_ab['n']))

    # print kit: facilitator guide, planning sheet, calibration sheet
    order = [2, 0, 3, 1]
    guide = '<p class="intro">ישיבת צוות של 45 דקות. המנחה: המנהל או המנהלת. המטרה: כל צוות יוצא עם צעד אחד לשלושה שבועות.</p>'
    guide += ''.join('<div class="pk-step"><h2>%d דק\' · %s</h2>%s</div>' % (m, E(n), re.sub(r'<a [^>]*>(.*?)</a>', r'\1', h)) for n, m, h in steps)
    plan = ('<p class="intro">ממלאים בצוות. בישיבה הבאה מביאים את העדות.</p><table class="obs"><tbody>'
            '<tr><th>צוות / שכבה / מקצוע</th><td></td></tr><tr><th>היכולת שבחרנו</th><td></td></tr>'
            '<tr><th>איפה רוב הכיתה עכשיו</th><td>מתחיל &nbsp; · &nbsp; מתפתח &nbsp; · &nbsp; מיומן &nbsp; · &nbsp; מוביל</td></tr>'
            '<tr><th>הצעד: מ___ ל___</th><td></td></tr><tr><th>הפעילות מהאתר</th><td></td></tr>'
            '<tr><th>מתי (3 פעמים ב-3 שבועות)</th><td></td></tr><tr><th>איזו עדות נביא</th><td></td></tr></tbody></table>'
            '<p class="legend"><b>היכולות ב%s:</b> %s</p>') % (E(s['n']), ' · '.join(E(a['n']) for a in s['ab']))
    calsh = '<p class="intro"><b>המצב:</b> %s</p><p class="legend">כתבו ליד כל תיאור: 1 מתחיל · 2 מתפתח · 3 מיומן · 4 מוביל, ומילה אחת: על מה הסתכלתם?</p>' % E(cal['sc'])
    order = [2, 0, 3, 1]
    calsh += ''.join('<div class="pk-cal"><p>%s</p><p class="legend">רמה: ____ &nbsp; למה: ______________________________</p></div>' % E(cal['lv'][i][0]) for i in order)
    guide += '<p class="legend"><b>פתרון דף הכיול, לפי הסדר בדף:</b> %s.</p>' % ', '.join(LEVELS[i] for i in order)
    out = kit_head('ישיבת צוות: ' + s['n'], 'staff-%s.html' % c.lower()).replace('</head>', '<style>.pk-step{break-inside:avoid;margin:0 0 3mm}.pk-step h2{font-size:12pt;margin:0 0 1mm}.pk-step p,.pk-step li{font-size:10pt;margin:.5mm 0}.pk-step .say{font-style:italic}.pk-cal{border:1px solid #c9cad8;border-radius:2mm;padding:2mm 3mm;margin:0 0 2.5mm;font-size:10pt}.pk-cal p{margin:.5mm 0}.obs th{width:38%;text-align:start;background:#ECEBF5!important;color:#29275E!important}.obs td{height:11mm}</style></head>', 1)
    out += sheet('מדריך למנחה', 'למנהל', 'ישיבת צוות: ' + s['n'], guide, s['n'])
    out += sheet('תכנון הצעד', 'לצוות', 'תכנון הצעד: ' + s['n'], plan, s['n'])
    out += sheet('דף כיול', 'לכל מורה', 'איך נראית כל רמה: ' + cal_ab['n'], calsh, s['n'])
    open('print-staff-%s.html' % c.lower(), 'w', encoding='utf-8').write(out + KIT_END)

hub_s = (lead_hero('ישיבות צוות', 'ערכות לישיבת צוות',
    'שלוש ערכות של 45 דקות, אחת לכל מיומנות ליבה. המנהל או המנהלת מעבירים אותן בעצמם, בלי הכנה מוקדמת של המורים.')
  + '<div style="%s"><section class="wrap block"><ul class="core-grid core3">%s</ul></section>'
    '<section class="wrap block"><h2>אותו מבנה בכל ערכה</h2><ol class="steps sf-five">%s</ol>'
    '<p class="small">אחרי שלושה שבועות כל צוות מביא עדות אחת. זו גם הכנה טובה למפגש המנהלים על מדידה והערכה מעצבת.</p></section>'
    '<section class="wrap block">%s</section></div>') % (
    LEAD_STY, _cards, ''.join('<li><b>%d דק\'</b><span>%s</span></li>' % (m, E(n)) for n, m in _S.AGENDA), LEAD_NOTE)
page('staff.html', 'ערכות לישיבת צוות | מרכז הל"ה למיומנויות',
     'שלוש ערכות לישיבת צוות של 45 דקות, אחת לכל מיומנות ליבה של חולון, שהמנהל מעביר בעצמו.', hub_s)
LEAD_TOOLS.append(('staff.html', 'ערכות לישיבת צוות', '45 דקות לכל מיומנות ליבה, שהמנהל מעביר בעצמו: חווים, מכיילים, בוחרים צעד.'))
LEAD_PARTS['staff'] = '''
.sf-top{display:grid;grid-template-columns:minmax(0,1fr) 22rem;gap:1.5rem;align-items:start}
.sf-time{list-style:none;padding:0;margin:0;display:flex;flex-direction:column;gap:.4rem}
.sf-time li{display:flex;gap:.8rem;align-items:baseline;background:var(--bg);border-radius:10px;padding:.5rem .8rem;border-inline-start:5px solid var(--fam)}
.sf-min{display:inline-block;min-width:3.6rem;font-weight:700;color:var(--fam-d)}
.sf-step{border:1px solid var(--line);border-inline-start:6px solid var(--fam);border-radius:var(--radius);padding:1rem 1.3rem;margin:0 0 1rem;background:#fff}
.sf-step h3{margin:0 0 .4rem;color:var(--navy)}.sf-step p{margin:.35rem 0}
.sf-step .say{font-size:1.08rem;background:var(--fam-l);border-radius:10px;padding:.5rem .8rem}
.sf-five{grid-template-columns:repeat(5,1fr)}
@media (max-width:980px){.sf-five{grid-template-columns:1fr 1fr}}
@media (max-width:820px){.sf-top{grid-template-columns:1fr}}
'''
