"""README.md から、ホームページに貼り付ける rdsg.html を生成する。
使い方: python3 scripts/build_html.py README.md > rdsg.html
"""
import re, html, sys
src=open(sys.argv[1],encoding='utf-8').read()
mode='style'
S={ # inline styles
 'root':'max-width:860px;margin:0 auto;line-height:1.8;color:#24292f;font-family:system-ui,-apple-system,"Segoe UI","Hiragino Sans","Noto Sans JP",sans-serif;',
 'h1':'font-size:1.9em;margin:0 0 .6em;padding-bottom:.3em;border-bottom:1px solid #d0d7de;',
 'h2':'font-size:1.5em;margin:2em 0 .6em;padding-bottom:.3em;border-bottom:1px solid #d0d7de;',
 'h3':'font-size:1.2em;margin:1.6em 0 .4em;',
 'p':'margin:.6em 0;',
 'ul':'margin:.4em 0 .8em;padding-left:1.6em;',
 'li':'margin:.2em 0;',
 'code':'font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:.9em;background:#eff1f3;padding:.1em .35em;border-radius:4px;',
 'pre':'font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:.9em;line-height:1.5;background:#f6f8fa;border:1px solid #d0d7de;border-radius:6px;padding:12px 16px;overflow-x:auto;margin:.8em 0;',
 'note':'margin:1em 0;padding:.6em 1em;border-left:4px solid #0969da;background:#f0f6ff;border-radius:0 6px 6px 0;',
 'notet':'font-weight:bold;color:#0969da;margin:0 0 .2em;',
 'a':'color:#0969da;text-decoration:underline;',
}
def at(k): return f' style="{S[k]}"' if mode=='inline' else ''
def slug(t):
    m=re.match(r'((?:SC|NC)-\d+)',t)
    if m: s=t.lower()
    else: s={'RDSGとは':'about','目次':'toc','Refate Datapack Style Guide (Beta)':'rdsg'}.get(t,t.lower())
    return re.sub(r'[^\w\-]+','-',s.replace(' ','-')).strip('-')
def inline(t):
    parts=re.split(r'(`[^`]+`)',t); out=''
    for p in parts:
        if p.startswith('`'): out+=f'<code{at("code")}>{html.escape(p[1:-1])}</code>'
        else:
            e=html.escape(p)
            e=re.sub(r'\[([^\]]+)\]\(((?:#|https://)[^)]+)\)',lambda m:f'<a href="{m.group(2)}"{at("a")}>{m.group(1)}</a>',e)
            out+=e
    return out
lines=src.split('\n'); i=0; o=[]
while i<len(lines):
    l=lines[i]
    if l.startswith('```'):
        i+=1; buf=[]
        while not lines[i].startswith('```'): buf.append(lines[i]); i+=1
        o.append(f'<pre{at("pre")}><code>{html.escape(chr(10).join(buf))}</code></pre>'); i+=1; continue
    m=re.match(r'(#{1,3}) (.*)',l)
    if m:
        n=len(m.group(1)); t=m.group(2)
        o.append(f'<h{n} id="{slug(t)}"{at("h%d"%n)}>{html.escape(t)}</h{n}>'); i+=1; continue
    if l.startswith('> [!NOTE]'):
        i+=1; buf=[]
        while i<len(lines) and lines[i].startswith('>'): buf.append(lines[i][1:].strip()); i+=1
        o.append(f'<div class="rdsg-note"{at("note")}><p class="rdsg-note-title"{at("notet")}>Note</p><p{at("p") if mode=="inline" else ""} style="margin:0;"'.replace(' style="margin:0;"','' if mode!='inline' else '') + '>' + '<br>\n'.join(inline(b) for b in buf)+'</p></div>')
        continue
    if l.startswith('- '):
        items=[]
        while i<len(lines) and (lines[i].startswith('- ') or lines[i].startswith('  ')):
            if lines[i].startswith('- '): items.append(lines[i][2:])
            else: items[-1]+='<br>'+lines[i].strip()
            i+=1
        o.append(f'<ul{at("ul")}>'+''.join(f'<li{at("li")}>'+'<br>'.join(inline(x) for x in it.split('<br>'))+'</li>' for it in items)+'</ul>'); continue
    if l.strip()=='' : i+=1; continue
    o.append(f'<p{at("p")}>{inline(l)}</p>'); i+=1
body='\n'.join(o)
css='''<style>
.rdsg{max-width:860px;margin:0 auto;line-height:1.8;color:#24292f;font-family:system-ui,-apple-system,"Segoe UI","Hiragino Sans","Noto Sans JP",sans-serif}
.rdsg h1{font-size:1.9em;margin:0 0 .6em;padding-bottom:.3em;border-bottom:1px solid #d0d7de}
.rdsg h2{font-size:1.5em;margin:2em 0 .6em;padding-bottom:.3em;border-bottom:1px solid #d0d7de}
.rdsg h3{font-size:1.2em;margin:1.6em 0 .4em}
.rdsg h1,.rdsg h2,.rdsg h3{scroll-margin-top:80px}
.rdsg p{margin:.6em 0}
.rdsg ul{margin:.4em 0 .8em;padding-left:1.6em;list-style:disc}
.rdsg li{margin:.2em 0}
.rdsg code{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:.9em;background:#eff1f3;padding:.1em .35em;border-radius:4px}
.rdsg pre{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:.9em;line-height:1.5;background:#f6f8fa;border:1px solid #d0d7de;border-radius:6px;padding:12px 16px;overflow-x:auto;margin:.8em 0}
.rdsg pre code{background:none;padding:0;font-size:1em}
.rdsg a{color:#0969da;text-decoration:underline;overflow-wrap:anywhere}
.rdsg .rdsg-note{margin:1em 0;padding:.6em 1em;border-left:4px solid #0969da;background:#f0f6ff;border-radius:0 6px 6px 0}
.rdsg .rdsg-note p{margin:0}
.rdsg .rdsg-note .rdsg-note-title{font-weight:bold;color:#0969da;margin-bottom:.2em}
</style>
'''
if mode=='inline':
    body=body.replace(f'<pre{at("pre")}><code>',f'<pre{at("pre")}><code style="background:none;padding:0;">')
    print(f'<div class="rdsg"{at("root")}>\n{body}\n</div>')
else:
    print(css+f'<div class="rdsg">\n{body}\n</div>')
