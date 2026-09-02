import json, html

CSS = """
  :root { --ink:#1E1B17; --paper:#FCFBF8; --gold:#B19A55; --gold-soft:#C9BB9C; --muted:#6E675C; --hairline:#E5DFD2; --band:#0E0D0B; --card:#FFFFFF; }
  * { box-sizing:border-box; } html,body { margin:0; padding:0; }
  body { background:var(--paper); color:var(--ink); font-family:'Jost','Segoe UI',sans-serif; font-weight:300; }
  .band { background:var(--band); color:#fff; padding:2.6rem 1.5rem 2.3rem; text-align:center; }
  .band .eyebrow { font-family:'Montserrat',sans-serif; font-weight:500; font-size:.7rem; letter-spacing:.38em; text-indent:.38em; color:var(--gold-soft); }
  .band h1 { font-family:'Cormorant Garamond',Georgia,serif; font-weight:500; font-size:clamp(2rem,5vw,2.8rem); letter-spacing:.03em; margin:.5rem 0 0; }
  .band .sub { font-family:'Cormorant Garamond',serif; font-style:italic; font-size:1rem; color:#CFC7B8; margin:.7rem auto 0; max-width:36rem; }
  .wrap { max-width:46rem; margin:0 auto; padding:1.2rem 1.25rem 4rem; }
  .sec { background:var(--card); border:1px solid var(--hairline); border-radius:3px; margin-top:1rem; padding:.4rem 1.15rem 1.15rem; }
  .sec h2 { display:flex; align-items:center; gap:.8rem; font-family:'Montserrat',sans-serif; font-weight:500; font-size:.74rem; letter-spacing:.22em; text-transform:uppercase; color:var(--gold); margin:.8rem 0 .1rem; }
  .sec h2::after { content:''; flex:1; height:1px; background:var(--hairline); }
  .sec .help { font-family:'Cormorant Garamond',serif; font-style:italic; font-size:.95rem; color:var(--muted); margin:.4rem 0 0; }
  .f { margin-top:.95rem; }
  .f > label.t { display:block; font-family:'Montserrat',sans-serif; font-size:.6rem; letter-spacing:.16em; text-transform:uppercase; color:var(--muted); margin-bottom:.32rem; }
  .f > label.t .req { color:var(--gold); }
  input[type=text],input[type=email],textarea,select { font-family:'Jost',sans-serif; font-weight:300; font-size:.95rem; color:var(--ink); background:#FDFCF9; border:1px solid var(--hairline); border-radius:2px; padding:.45rem .6rem; outline:none; width:100%; }
  input:focus,textarea:focus,select:focus { border-color:var(--gold); }
  textarea { min-height:3.4rem; resize:vertical; }
  .opts { display:flex; flex-wrap:wrap; gap:.4rem; }
  .opts label { font-size:.8rem; font-weight:400; color:var(--muted); background:#fff; border:1px solid var(--hairline); border-radius:999px; padding:.25rem .7rem; cursor:pointer; user-select:none; }
  .opts input { position:absolute; opacity:0; pointer-events:none; }
  .opts label:has(input:checked) { background:var(--band); border-color:var(--band); color:#fff; }
  .gridrow { display:grid; grid-template-columns:1fr auto; gap:.35rem 1rem; align-items:center; margin-top:.55rem; }
  .gridrow .nm { font-size:.92rem; }
  .submitrow { margin-top:1.6rem; text-align:center; }
  .submitrow button { font-family:'Montserrat',sans-serif; font-weight:500; font-size:.72rem; letter-spacing:.24em; text-transform:uppercase; color:#fff; background:var(--band); border:1px solid var(--band); border-radius:999px; padding:.85rem 2.4rem; cursor:pointer; }
  .submitrow button:hover { background:#2a261f; }
  .submitrow .note { font-family:'Cormorant Garamond',serif; font-style:italic; font-size:.9rem; color:var(--muted); margin-top:.7rem; }
  .thanks { display:none; text-align:center; padding:4rem 1rem; }
  .thanks .big { font-family:'Cormorant Garamond',serif; font-weight:500; font-size:2rem; }
  .thanks p { color:var(--muted); font-size:1rem; margin-top:.8rem; }
  .thanks .rule { width:1.5in; height:1px; background:var(--gold-soft); margin:1.2rem auto 0; }
  .foot { margin-top:2.5rem; border-top:1px solid var(--hairline); padding-top:1.4rem; text-align:center; }
  .foot .agent { font-family:'Montserrat',sans-serif; font-weight:500; font-size:.78rem; letter-spacing:.3em; text-indent:.3em; text-transform:uppercase; }
  .foot .title { font-family:'Montserrat',sans-serif; font-size:.58rem; letter-spacing:.3em; text-indent:.3em; text-transform:uppercase; color:var(--gold); margin-top:.4rem; }
  .foot .contact { font-size:.82rem; color:var(--muted); margin-top:.55rem; }
  .foot .contact a { color:var(--muted); text-decoration:none; }
  .foot .contact a:hover { color:var(--gold); }

  .socials { display:flex; gap:1.1rem; justify-content:center; margin-top:.8rem; }
  .socials a { color:var(--muted); }
  .socials a:hover { color:var(--gold); }
  .socials svg { width:20px; height:20px; display:block; }

"""

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,500&family=Montserrat:wght@400;500&family=Jost:wght@300;400;500&display=swap">'

FOOT = """<footer class="foot">
  <div class="agent">Cindy Litzinger</div>
  <div class="title">REALTOR&reg; &middot; Luxury Real Estate &middot; eXp Realty</div>
  <div class="contact"><a href="tel:8054781412">805.478.1412</a> &middot; <a href="mailto:cindy@luxandland.com">cindy@luxandland.com</a> &middot; <a href="https://luxandland.com" target="_blank" rel="noopener">luxandland.com</a></div>
  <div class="socials">
    <a href="https://www.instagram.com/realcindylitz/" target="_blank" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24"><rect x="2.5" y="2.5" width="19" height="19" rx="5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17.2" cy="6.8" r="1.3" fill="currentColor"/></svg></a>
    <a href="https://www.facebook.com/realcindylitz" target="_blank" rel="noopener" aria-label="Facebook"><svg viewBox="0 0 24 24"><path fill="currentColor" d="M13.5 21v-7h2.6l.4-3h-3V9.1c0-.9.3-1.5 1.6-1.5h1.5V4.9c-.3 0-1.2-.1-2.2-.1-2.2 0-3.7 1.3-3.7 3.8V11H8v3h2.7v7h2.8z"/></svg></a>
    <a href="https://www.youtube.com/@luxandland" target="_blank" rel="noopener" aria-label="YouTube"><svg viewBox="0 0 24 24"><rect x="2" y="5.5" width="20" height="13" rx="3.5" fill="currentColor"/><path fill="#FCFBF8" d="M10 9.2l5.5 2.8-5.5 2.8z"/></svg></a>
  </div>
  <div class="contact" style="font-size:.7rem;margin-top:.5rem;">Lic. # 2055885 &middot; Broker Lic. # 02188495</div>
</footer>"""

def esc(s): return html.escape(s, quote=True)

def render(fields, action, page_history, title, subtitle, slug, email_mirror=None, skip_entries=(), grid_help=None):
    out = []
    out.append(f'<form id="gf" action="{action}" method="POST" target="gf_iframe">')
    out.append(f'<input type="hidden" name="pageHistory" value="{page_history}">')
    out.append('<div class="sec">')
    # leading email field (responder input)
    out.append('<div class="f"><label class="t">Your email <span class="req">*</span></label>'
               f'<input type="email" name="emailAddress" required id="emailfield"></div>')
    if email_mirror:
        out.append(f'<input type="hidden" name="entry.{email_mirror}" id="emailmirror">')
    open_sec = True
    grid_open = False
    for f in fields:
        if f['type'] == 'section':
            if grid_open: out.append('</div>'); grid_open = False
            if open_sec: out.append('</div>')
            out.append(f'<div class="sec"><h2>{esc(f["title"])}</h2>')
            open_sec = True
            continue
        if f.get('entry') in skip_entries: continue
        t, entry, ftitle, opts, req = f['type'], f['entry'], f['title'], f['opts'], f['req']
        name = f'entry.{entry}'
        reqattr = ' required' if req else ''
        reqmark = ' <span class="req">*</span>' if req else ''
        if t == 7:
            if not grid_open:
                gh = grid_help or 'For each item: does it stay with the home, go with you, or is it negotiable?'
                out.append(f'<p class="help">{esc(gh)}</p><div>')
                grid_open = True
            rowname = esc(f['row'][0]) if isinstance(f['row'], list) else esc(str(f['row']))
            chips = ''.join(f'<label><input type="radio" name="{name}" value="{esc(o)}">{esc(o)}</label>' for o in opts)
            out.append(f'<div class="gridrow"><span class="nm">{rowname}</span><span class="opts">{chips}</span></div>')
            continue
        if grid_open: out.append('</div>'); grid_open = False
        if t == 0:
            out.append(f'<div class="f"><label class="t">{esc(ftitle)}{reqmark}</label><input type="text" name="{name}"{reqattr}></div>')
        elif t == 1:
            out.append(f'<div class="f"><label class="t">{esc(ftitle)}{reqmark}</label><textarea name="{name}"{reqattr}></textarea></div>')
        elif t == 2:
            chips = ''.join(f'<label><input type="radio" name="{name}" value="{esc(o)}">{esc(o)}</label>' for o in opts)
            out.append(f'<div class="f"><label class="t">{esc(ftitle)}{reqmark}</label><span class="opts">{chips}</span></div>')
        elif t == 3:
            options = '<option value="" selected>Choose…</option>' + ''.join(f'<option value="{esc(o)}">{esc(o)}</option>' for o in opts)
            out.append(f'<div class="f"><label class="t">{esc(ftitle)}{reqmark}</label><select name="{name}"{reqattr}>{options}</select></div>')
        elif t == 4:
            chips = ''.join(f'<label><input type="checkbox" name="{name}" value="{esc(o)}">{esc(o)}</label>' for o in opts)
            out.append(f'<div class="f"><label class="t">{esc(ftitle)}{reqmark}</label><span class="opts">{chips}</span></div>')
    if grid_open: out.append('</div>')
    if open_sec: out.append('</div>')
    out.append('<div class="submitrow"><button type="submit">Submit</button>'
               '<p class="note">Skip anything that doesn&rsquo;t apply &mdash; every answer helps.</p>'
               '<p class="note" id="savenote" style="margin-top:.2rem"></p></div>')
    out.append('</form>')
    body = '\n'.join(out)
    mirror_js = "document.getElementById('emailmirror').value = document.getElementById('emailfield').value;" if email_mirror else ""
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
{FONTS}
<style>{CSS}</style></head><body>
<header class="band">
  <div class="eyebrow">CINDY LITZINGER &middot; LUXURY AND LAND &middot; EXP REALTY</div>
  <h1>{esc(title)}</h1>
  <div class="sub">{subtitle}</div>
</header>
<div class="wrap">
  <div id="formwrap">{body}</div>
  <div class="thanks" id="thanks">
    <div class="big">Thank you.</div>
    <p>Your answers are in &mdash; we&rsquo;ll take it from here.<br>Anything you want to add later, just reply to our email.</p>
    <div class="rule"></div>
  </div>
  {FOOT}
</div>
<iframe name="gf_iframe" style="display:none"></iframe>
<script>
let submitted = false;
const KEY = 'llform-{slug}';
let LS; try {{ LS = window.localStorage; LS.getItem(KEY); }} catch (e) {{ LS = null; }}
const gf = document.getElementById('gf');
if (LS) {{
  document.getElementById('savenote').textContent = 'Your progress saves automatically on this device — come back any time before submitting.';
  const store = JSON.parse(LS.getItem(KEY) || '{{}}');
  for (const el of gf.elements) {{
    if (!el.name || el.type === 'hidden') continue;
    const v = store[el.name];
    if (v === undefined) continue;
    if (el.type === 'radio' || el.type === 'checkbox') {{
      if (Array.isArray(v) ? v.includes(el.value) : v === el.value) el.checked = true;
    }} else el.value = v;
  }}
  gf.addEventListener('input', function() {{
    const d = {{}};
    for (const el of gf.elements) {{
      if (!el.name || el.type === 'hidden' || el.tagName === 'BUTTON') continue;
      if (el.type === 'radio') {{ if (el.checked) d[el.name] = el.value; }}
      else if (el.type === 'checkbox') {{ if (el.checked) (d[el.name] = d[el.name] || []).push(el.value); }}
      else d[el.name] = el.value;
    }}
    LS.setItem(KEY, JSON.stringify(d));
  }});
}}
gf.addEventListener('submit', function() {{
  {mirror_js}
  submitted = true;
}});
document.querySelector('iframe[name=gf_iframe]').addEventListener('load', function() {{
  if (!submitted) return;
  if (LS) LS.removeItem(KEY);
  document.getElementById('formwrap').style.display = 'none';
  document.getElementById('thanks').style.display = 'block';
  window.scrollTo(0, 0);
}});
</script>
</body></html>"""

f1 = json.load(open('f1_fields.json'))
f2 = json.load(open('f2_fields.json'))

page1 = render(
    f1,
    'https://docs.google.com/forms/d/e/1FAIpQLSetfjLZPiHrvYD59gfbj0ISDicUFo3Q8CHkCBrDIgSgJarsPA/formResponse',
    '0,1,2,3,4,5,6,7',
    'Pre-Listing Questionnaire',
    'A few questions before our appointment &mdash; your answers help us hit the ground running.',
    'prelisting',
    email_mirror=1467055384,
    skip_entries=(1467055384,),
)
open('prelisting.html', 'w', encoding='utf-8').write(page1)

page2 = render(
    f2,
    'https://docs.google.com/forms/d/e/1FAIpQLSca7lqJVuIF9tW_KpVCEP2RqAjonHfMFPAnsmfhoGrQnzRiDQ/formResponse',
    '0,1,2,3',
    'Property Information Form',
    'To ensure a seamless transition for you and the upcoming owners, please share the following property details, where applicable.',
    'propertyinfo',
)
open('property-info.html', 'w', encoding='utf-8').write(page2)
print('written', len(page1), len(page2))
