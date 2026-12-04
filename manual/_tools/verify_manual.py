# -*- coding: utf-8 -*-
"""매뉴얼 검사 — usage: python verify_manual.py <repoDir>
   ① 그림 파일·표시점(0~100%) ② 범례 수 = 표시점 수 ③ 예제 수치(_example.json)가 본문에 있음 ④ 내부 링크 ⑤ 앱 매뉴얼 단추 · SW (허가조서판)"""
import sys, os, re, json
repo = sys.argv[1]; M = os.path.join(repo, 'manual'); ok = True
def chk(name, cond, info=''):
    global ok; ok &= bool(cond); print(('✓' if cond else '✗'), name, info)
h = open(os.path.join(M, 'index.html'), encoding='utf-8').read()
marks = json.load(open(os.path.join(M, 'images', '_marks.json'), encoding='utf-8'))
ex = json.load(open(os.path.join(M, '_tools', '_example.json'), encoding='utf-8'))
figs = re.findall(r'<figure class="shot[^"]*" id="fig-([^"]+)">(.*?)</figure>', h, re.S)
chk('그림 수 = 캡처 수', len(figs) == len(marks), f'{len(figs)}/{len(marks)}')
chk('그림 파일 존재', all(os.path.exists(os.path.join(M, 'images', k + '.webp')) for k in marks))
out = [f'{k}:{m.get("label")}' for k, v in marks.items() for m in v['marks'] if 'x' not in m or m['x'] < 0 or m['y'] < 0 or m['x'] + m['w'] > 100.5 or m['y'] + m['h'] > 100.5]
chk('표시점이 이미지 안', not out, str(out[:5]))
bad = [sid for sid, body in figs if body.count('<li><b>') != len(marks[sid]['marks'])]
chk('범례 수 = 표시점 수', not bad, str(bad))
need = [ex['calc'], ex['afterJudge'], ex['full']['prog'], ex['onlyReal'], ex['subItem']['law'], ex['pdf']['val']['projectName']]
miss = [n for n in need if n not in h]
chk('예제 수치가 본문에 있음', not miss, str(miss))
chk('예제 선판정', ex['judge']['n'] == 140 and ex['judge']['tiers'] == [4, 59, 45, 32] and f"{ex['judge']['n']}항목 채움" in h and ex['autoFix']['left'] == 0 and f"{ex['autoN']}칸" in h)
chk('예제 출력 쪽수', ex['pagesAll'] == 13 and ex['pagesSel'] == 3 and ex['full']['none'] == '0칸')
ids = set(re.findall(r'id="([^"]+)"', h)); links = set(re.findall(r'href="#([^"]+)"', h))
chk('내부 링크', links <= ids, str(sorted(links - ids)[:5]))
chk('법령 판 표기', '2026.2.27. 시행' in h and '제2026-360호' in h and '제2024-206호' in h and '&lt;개정 2024. 7. 1.&gt;' in h)
chk('주민등록번호 모양 없음', not re.search(r'\d{6}-\d{7}', h))
app = open(os.path.join(repo, 'index.html'), encoding='utf-8').read()
chk('앱 — 매뉴얼 단추', 'class="tb tb-manual"' in app and 'Building-Permit-Report/manual/' in app and '매뉴얼은 인터넷 연결 시 열립니다' in app)
sw = open(os.path.join(repo, 'sw.js'), encoding='utf-8').read()
chk('SW — 매뉴얼 프리캐시 안 함', "'./manual" not in sw and '"./manual' not in sw and re.search(r"permit-v6\.1\.\d+", sw) is not None)
import json as _j
_m=re.search(r'const ORD=(\{.*?\});\s*\n', app, re.S); _o=_j.loads(_m.group(1)) if _m else {'L':{}}
chk('조례 51곳 — 시 · 군 이름이 본문에 있음', len(_o['L'])==51 and all(k in h for k in _o['L']))
chk('v6.1.17 본문', '(v6.1.17)' in h and 'v6.1.17 (2026-11-13)' in h and '세부 호 자동 선택' in h and '토지 형질변경' in h and 'v6.1.16 (2026-11-13)' in h and 'v6.1.13 (2026-11-13)' in h and '102법령 · 159항목' in h and '건축주 구분' in h and 'v6.1.12 (2026-11-13)' in h and '2024. 5. 17. 시행' in h and 'id="s4-5">4-5. 조례 값' in h and 'id="fig-s27_ord"' in h and 'id="fig-s28_pg"' in h and 'v6.1.10 (2026-11-13)' in h and '근거 수치를 비고에' in h)
chk('v6.1.22 본문', '(v6.1.22)' in h and 'v6.1.22 (2026-11-20)' in h and 'v6.1.18 (2026-11-14)' in h and 'id="fig-s29_auto"' in h and '확인 필요만' in h and '기본 체크 — 채운 뒤 「확인 필요 ③」' in h and '세움터 서식(v6.1.22)' in h and '도면 비율 대조' in h and '2026. 7. 8. 이후는 국토교통부고시 제2026-360호' in h)
chk('v6.1.23 본문', '(v6.1.23)' in h and 'v6.1.23 (2026-11-24)' in h and '📝 개정 메모' in h and '1 ~ 3호 거리 범위' in h)
chk('v6.1.26 본문', '(v6.1.26)' in h and 'v6.1.26 (2026-11-27)' in h and 'id="s3-17"' in h and all('id="fig-'+k+'"' in h for k in ['s30_pkchk','s31_k24','s32_cover24','s33_a4_24']) and ex['k24']['prog'] in h and ex['pages24'] == 2 and '국가 기준' in h and '별지 제24호서식' in h)
chk('v6.1.27 본문', '(v6.1.27)' in h and 'v6.1.27 (2026-11-27)' in h and 'id="fig-s34_ab"' in h and ex['ab']['prog'] in h and '준공 설계개요 선판정' in h and '별표 5' in h and '선판정(해당 없음 · 준공 대조)' in h)
chk('v6.1.28 본문', '(v6.1.28)' in h and 'v6.1.28 (2026-11-27)' in h and 'id="fig-s35_ms"' in h and ex['ab']['chg']['s'] in h and ex['ms']['chg']['s'] in h and '변경 유형 후보 (v6.1.28)' in h and '적용 법규 변동 (v6.1.28)' in h and '현장 실측 대조 (v6.1.28)' in h and '제12조제3항' in h and '제19조제1항' in h)
chk('v6.1.31 본문', 'v6.1.31 (2026-12-04)' in h and 'id="s3-18"' in h and 'id="fig-s36_xlsx"' in h and '137법령 · 209항목' in h and ex['full']['all'] == '209/209' and ex['naFill']['after'] == 0 and ex['xlsx']['hit'] == 7 and len(ex['xlsx']['miss']) == 2 and ex['xlsxAfter'] == '209/209' and '의제처리 법령' in h)
chk('선판정 답 = 세움터 견본(①~③ 묶음 — ④ 다른 답은 확인 필요에서 고침)', [d for d in ex['judgeCmp']['diff'] if not d.endswith('(묶음 4)')]==[] and ex['judgeCmp']['same']+len(ex['judgeCmp']['blank'])+len(ex['judgeCmp']['diff'])==ex['judge']['n'])
chk('PDF 있음', os.path.exists(os.path.join(M, 'BPR_사용자매뉴얼_Ver-6.1.pdf')))
sys.exit(0 if ok else 1)
