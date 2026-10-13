import copy, json, subprocess, sys
from pathlib import Path
base=Path('evaluation/package-repairs/p4/graph.json')
out=Path('evaluation/package-repairs/p4/graph-fixtures')
g=json.loads(base.read_text(encoding='utf-8'))
variants={}
v=copy.deepcopy(g); v['nodes'][1]['parent']='P4-MISSING'; variants['unresolved-parent-reference']=v
v=copy.deepcopy(g); v['nodes'][0]['links']=[{'kind':'relates','target':'P4-MISSING'}]; variants['unresolved-link-reference']=v
v=copy.deepcopy(g); v['nodes'][1]['type']='Epic'; v['nodes'][1]['labels']=['skill-trigger-test']; variants['invalid-native-hierarchy']=v
v=copy.deepcopy(g); v['nodes'][0]['parent']='P4-GRAPH-TEST'; variants['parent-cycle']=v
v=copy.deepcopy(g); v['nodes'].append({'local_key':'P4-GRAPH-OTHER','issue_key':None,'type':'Task','title':'Synthetic unrelated node for dependency-cycle validation','parent':None,'links':[{'kind':'blocks','target':'P4-GRAPH-STORY'}],'source':[],'ac_refs':[],'acs':[],'test_case_coverage':[],'labels':[],'fields':{},'readiness':{},'semantic_stage':'not-started','missing_data':[],'proposed_action':'create','reopen_intent':{},'amendments':[],'open_questions':[]}); v['nodes'][0]['links']=[{'kind':'blocks','target':'P4-GRAPH-OTHER'}]; variants['dependency-cycle']=v
v=copy.deepcopy(g); v['nodes'][0]['issue_key']='JTS-999'; v['key_map']['P4-GRAPH-STORY']='JTS-998'; variants['action-and-key-map-contradiction']=v
results=[]
validator='.agents/skills/ceox-ticket-architect/scripts/validate_graph.py'
for name, variant in variants.items():
    path=out/f'{name}.json'; path.write_text(json.dumps(variant,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    proc=subprocess.run([sys.executable,validator,str(path)],capture_output=True,text=True)
    results.append({'input':str(path).replace('\\','/'),'exit_code':proc.returncode,'stdout':proc.stdout.strip(),'stderr':proc.stderr.strip()})
report={'command_template':'python .agents/skills/ceox-ticket-architect/scripts/validate_graph.py <fixture.json>','source_graph':'evaluation/package-repairs/p4/graph.json','validator':validator,'cases':results}
(out/'results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
