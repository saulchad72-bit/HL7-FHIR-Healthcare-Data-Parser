import json
from pathlib import Path

def normalize(bundle):
    patients=[];encounters=[]
    for entry in bundle.get('entry',[]):
        r=entry['resource'];typ=r.get('resourceType')
        if typ=='Patient':patients.append({'id':r['id'],'family':r.get('name',[{}])[0].get('family'),'gender':r.get('gender')})
        elif typ=='Encounter':
            ref=r.get('subject',{}).get('reference','');encounters.append({'id':r['id'],'patient_id':ref.split('/')[-1],'status':r.get('status')})
    known={p['id'] for p in patients};missing=[e['id'] for e in encounters if e['patient_id'] not in known]
    return {'patients':patients,'encounters':encounters,'unmatched_encounters':missing}

def run(source,destination):
    result=normalize(json.loads(Path(source).read_text()));Path(destination).write_text(json.dumps(result,indent=2));return result
