from pathlib import Path
import json,uuid,shutil
p=Path(__file__).resolve().parent
def save(f,x):
 f.parent.mkdir(exist_ok=True,parents=True)
 f.write_text(json.dumps(x,indent=2),encoding='utf8')
def id20():return uuid.uuid4().hex[:20]
def load(f):return json.loads(f.read_text(encoding='utf-8-sig'))
if __name__=='__main__':
 for key,folder in [('Category','summary'),('Borough','borough')]:
  model=load(p/'SupportDesk.SemanticModel/model.bim')
  t=next(t for t in model['model']['tables'] if t['name']==key)
  import base64
  value=base64.b64encode((p/(folder+'.csv')).read_bytes()).decode()
  t['partitions'][0]['source']['expression'][1]='    Source = Csv.Document(Binary.FromText("'+value+'", BinaryEncoding.Base64), [Delimiter=",", Encoding=65001]),'
  save(p/'SupportDesk.SemanticModel/model.bim',model)
