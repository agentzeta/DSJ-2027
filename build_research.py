"""Rebuild the research routes from source fragments using Python stdlib."""
from pathlib import Path
import html,re,json
root=Path(__file__).parent
manifest=json.loads((root/'research-source/manifest.json').read_text())
out=root/'research';out.mkdir(exist_ok=True)
def inline(s):
    s=html.escape(s)
    s=re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',r'<a href="\2" rel="noopener noreferrer">\1</a>',s)
    s=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',s)
    return re.sub(r'\*([^*]+)\*',r'<em>\1</em>',s)
def render(s):
    blocks=[]
    for b in re.split(r'\n\s*\n',s.strip()):
        if b=='---':blocks.append('<hr>');continue
        if b.startswith('### '):blocks.append('<h3>'+inline(b[4:])+'</h3>');continue
        if b.startswith('## '):blocks.append('<h2>'+inline(b[3:])+'</h2>');continue
        lines=b.splitlines()
        if all(re.match(r'^\d+\. ',x) for x in lines):blocks.append('<ol>'+''.join('<li>'+inline(re.sub(r'^\d+\. ','',x))+'</li>' for x in lines)+'</ol>')
        elif all(x.startswith('- ') for x in lines):blocks.append('<ul>'+''.join('<li>'+inline(x[2:])+'</li>' for x in lines)+'</ul>')
        else:blocks.append('<p>'+inline(' '.join(lines))+'</p>')
    return '\n'.join(blocks)
for item in manifest:
    text=''.join((root/'research-source'/f).read_text() for f in item['parts'])
    assert len(text.split())==item['words']
    title,subtitle,meta,body=text.split('\n\n',3)
    h=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title[2:])} | Digital Securities Journal</title><link rel="stylesheet" href="/research.css"></head><body><header><a href="/">Digital Securities Journal</a><small>Research preview · December 2026</small></header><main><a href="/#research">← All research</a><p class="kicker">Research essay · {item['words']:,} words</p><h1>{html.escape(title[2:])}</h1><p class="subtitle">{html.escape(subtitle.strip('*'))}</p><aside class="note">Research preview. Editorial and specialist review pending. General research commentary; not investment or legal advice. The publisher has commercial interests in financial infrastructure.</aside>{render(body)}<footer><a href="/#research">Return to the issue</a></footer></main></body></html>"""
    (out/(item['slug']+'.html')).write_text(h)
print('Generated',len(manifest),'research pages.')
