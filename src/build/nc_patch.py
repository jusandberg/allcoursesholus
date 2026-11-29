# Rebuilds Nutritional Counselling lessons from build/nc-book/l<N>.json straight into data/nc.js,
# using the same mapping as ncBook() in normalize.js, without regenerating other courses.
# Usage: python3 build/nc_patch.py 9 10
import json, sys, os
H = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(H, '..', 'dist', 'courses', 'player', 'data', 'nc.js')
s = open(P).read(); key = 'window.HOLUS_DATA["nc"]='; i = s.index(key) + len(key)
d, end = json.JSONDecoder().raw_decode(s[i:])
def opts(o): return [{'label': x} if isinstance(x, str) else {'label': x.get('label') or x.get('text') or '', 'correct': bool(x.get('correct')), 'feedback': x.get('feedback') or ''} for x in (o or [])]
for n in map(int, sys.argv[1:]):
    B = json.load(open(os.path.join(H, 'nc-book', f'l{n}.json')))
    L = next(l for l in d['lessons'] if l['n'] == n)
    L['kicker'] = B.get('kicker') or L['kicker']; L['perStepChapter'] = True
    L['steps'] = [{k: v for k, v in dict(id=x['id'], chapter=x['title'], title=x['title'], highYield=x.get('highYield'), teach=x['teach'], visual=x.get('visual'), keyPoints=x.get('keyPoints'), mnemonic=x.get('mnemonic'), goodToKnow=x.get('goodToKnow'),
                   act={**x['act'], 'options': opts(x['act']['options'])} if x['act']['type'] == 'choice' else x['act']).items() if v is not None} for x in B['steps']]
    L['flashcards'] = B['flashcards']; L['quiz'] = B['quiz']
    print('lesson', n, len(L['steps']), 'steps')
open(P, 'w').write(s[:i] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + s[i + end:])
