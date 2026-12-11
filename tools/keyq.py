import sys,re
for n in sys.argv[1:]:
    t=open(f'src/lessons/l{int(n):02d}.md').read()
    print(f'=== L{n}: '+t.split('\n')[0][2:])
    sec=False
    for ln in t.split('\n'):
        s=ln.strip()
        if s.startswith('## خريطة'): sec=True
        if not s or s.startswith('|---') or s.startswith('🔗') or s.startswith('💡') or s.startswith('📌') or s.startswith('فكر'): continue
        if s.startswith('🧩'): s=s[:160]
        if s.startswith('#') or s.startswith('|') or '⭐' in s or s.startswith(('⚠️','🧠','🧩')) or sec:
            s=re.sub(r'⭐+','',s).replace('**','')
            print(s[:230])
