# HTML bundle template

A self-contained single-file skeleton. No external JavaScript, no CDN, no build step. Open
it with a double click in two years and it still works.

## Theme tokens

Six custom properties control the whole document. Change these and nothing else if you want
the bundle in your own colors. Everything below them is written in terms of these six.

```css
:root {
  --bg:      #fbfbfa;   /* page background */
  --surface: #ffffff;   /* cards, tabs, tables */
  --ink:     #1a1a18;   /* body text */
  --muted:   #6b6b66;   /* secondary text, labels */
  --line:    #e4e4e0;   /* borders and rules */
  --accent:  #2f6f62;   /* links, active tab, stat numerals */
}
```

Keep the contrast of `--ink` on `--bg` at 4.5:1 or better, and `--accent` on `--surface` at
4.5:1 or better, or the bundle stops being readable for some of the people you hand it to.

## Skeleton

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Session scribe: {DATE} {SLUG}</title>
<style>
  :root {
    --bg:#fbfbfa; --surface:#ffffff; --ink:#1a1a18;
    --muted:#6b6b66; --line:#e4e4e0; --accent:#2f6f62;
  }
  * { box-sizing:border-box; }
  body {
    margin:0; background:var(--bg); color:var(--ink); line-height:1.6;
    font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
  }
  .wrap { max-width:1000px; margin:0 auto; padding:32px 16px 64px; }
  header h1 { font-size:30px; line-height:1.2; margin:0 0 6px; letter-spacing:-0.02em; }
  header .sub { color:var(--muted); font-size:15px; margin:0 0 28px; }

  .stats { display:grid; grid-template-columns:repeat(auto-fit,minmax(130px,1fr));
           gap:12px; margin-bottom:28px; }
  .stat { background:var(--surface); border:1px solid var(--line);
          border-radius:10px; padding:16px; }
  .stat b { display:block; font-size:26px; color:var(--accent); font-variant-numeric:tabular-nums; }
  .stat span { font-size:12px; text-transform:uppercase; letter-spacing:0.07em; color:var(--muted); }

  nav { display:flex; gap:4px; overflow-x:auto; border-bottom:1px solid var(--line);
        margin-bottom:24px; position:sticky; top:0; background:var(--bg); padding-top:4px; }
  nav button { flex:0 0 auto; background:none; border:0; border-bottom:2px solid transparent;
               padding:11px 14px; font:inherit; font-size:14px; color:var(--muted);
               cursor:pointer; white-space:nowrap; }
  nav button[aria-selected="true"] { color:var(--accent); border-bottom-color:var(--accent); font-weight:600; }

  section[role="tabpanel"] { display:none; }
  section[role="tabpanel"].on { display:block; }

  .card { background:var(--surface); border:1px solid var(--line);
          border-radius:10px; padding:20px 22px; margin-bottom:16px; }
  .card h3 { margin:0 0 10px; font-size:17px; }
  .tag { display:inline-block; font-size:11px; text-transform:uppercase; letter-spacing:0.07em;
         padding:3px 9px; border-radius:99px; border:1px solid var(--line); color:var(--muted); }

  table { width:100%; border-collapse:collapse; font-size:14px; }
  th, td { text-align:left; padding:9px 10px; border-bottom:1px solid var(--line); vertical-align:top; }
  th { font-size:12px; text-transform:uppercase; letter-spacing:0.06em; color:var(--muted); font-weight:600; }
  td code { font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:13px; }

  pre.copy { background:var(--ink); color:#f4f4f2; padding:18px; border-radius:10px;
             overflow-x:auto; font-family:ui-monospace,SFMono-Regular,Menlo,monospace;
             font-size:13px; line-height:1.55; white-space:pre-wrap; }
  .copybtn { background:var(--accent); color:#fff; border:0; border-radius:7px;
             padding:9px 16px; font:inherit; font-size:14px; cursor:pointer; margin-bottom:10px; }

  @media (max-width:640px) { .wrap { padding:20px 16px 48px; } header h1 { font-size:24px; } }
</style>
</head>
<body>
<div class="wrap">

  <header>
    <h1>{TITLE}</h1>
    <p class="sub">{SCOPE_LINE} &middot; {BRANCH} &middot; generated {TIMESTAMP}</p>
  </header>

  <div class="stats">
    <div class="stat"><b>{N_COMMITS}</b><span>Commits</span></div>
    <div class="stat"><b>{N_FILES}</b><span>Files changed</span></div>
    <div class="stat"><b>+{N_ADD}/-{N_DEL}</b><span>Lines</span></div>
    <div class="stat"><b>{N_STREAMS}</b><span>Workstreams</span></div>
  </div>

  <nav role="tablist">
    <button role="tab" aria-selected="true"  onclick="show(0,this)">Overview</button>
    <button role="tab" aria-selected="false" onclick="show(1,this)">{STREAM_1}</button>
    <button role="tab" aria-selected="false" onclick="show(2,this)">Files</button>
    <button role="tab" aria-selected="false" onclick="show(3,this)">Handoff</button>
  </nav>

  <section role="tabpanel" class="on"> ... Overview ... </section>
  <section role="tabpanel">          ... Workstream ... </section>
  <section role="tabpanel">          ... Files ... </section>
  <section role="tabpanel">          ... Handoff ... </section>

</div>
<script>
function show(i, btn) {
  document.querySelectorAll('[role="tabpanel"]').forEach(function (p, n) {
    p.classList.toggle('on', n === i);
  });
  document.querySelectorAll('nav button').forEach(function (b) {
    b.setAttribute('aria-selected', b === btn ? 'true' : 'false');
  });
}
function copyBlock(id, btn) {
  var t = document.getElementById(id).innerText;
  navigator.clipboard.writeText(t).then(function () {
    var old = btn.textContent;
    btn.textContent = 'Copied';
    setTimeout(function () { btn.textContent = old; }, 1400);
  });
}
</script>
</body>
</html>
```

## Rules the template assumes

- One `<button role="tab">` per `<section role="tabpanel">`, in the same order. The Handoff
  tab is always last, and always present.
- The copy button pairs with a `<pre class="copy" id="...">`. Give each a unique id.
- No `<script src>`, no `<link rel="stylesheet">`, no web fonts. A bundle that needs the
  network is a bundle that breaks.
- Tables carry real `<th>` headers, so the file is readable by a screen reader and pasteable
  into a spreadsheet.
