"""English dashboard derived only from frozen forecasts; no model fitting."""
import argparse
import csv
import json
from datetime import datetime
from pathlib import Path
from .model_policy import is_active
from .reporting import model_name, product_name, group_name, TIMINGS

CORE = ('xgboost','catboost','lightgbm','histgb','ridge')
EXTRA = ('random_forest','sector_first','economic_ml_hybrid')
EXPLANATIONS = {
 'xgboost':'Shallow boosted trees learn nonlinear relationships between individual product-price changes and headline PPI.',
 'catboost':'Regularized boosted trees provide an independent nonlinear estimate and handle structural missing prices.',
 'lightgbm':'A strongly constrained tree booster tests an alternative way of learning product-price interactions.',
 'histgb':'Histogram-based gradient boosting provides a simpler tree-booster benchmark with native missing-value handling.',
 'ridge':'Regularized linear regression uses observed-value scaling, fold-local product eligibility and chronological tuning. Sparse missing inputs map to the observed training mean.',
 'random_forest':'Averages many decision trees to test a different nonlinear modelling assumption.',
 'sector_first':'Groups product changes into sector signals before fitting a regularized regression.',
 'economic_ml_hybrid':'Combines linear and boosting estimates built from NBS price signals.',
 'direct_tracker':'Tracks circulation-market price movements without calibration to headline PPI. This is a price index, not a PPI forecast.'}
TIMING_HELP = {
 'twentieth':'Current month 11–20 average prices compared with the previous month’s 11–20 averages. These are period averages, not point prices observed exactly on the 20th.',
 'final':'Average of current 1–10 and 11–20 prices compared with the same two periods in the previous month.',
 'early':'Current 1–10 prices compared with previous month 1–10 prices. No 11–20 prices enter this specification.',
 'early_carry':'Early-month changes plus previous 21–end to current 1–10 carry-in changes.'}

def month_name(value):
 return datetime.strptime(value,'%Y-%m').strftime('%B %Y')

def build_data(root,manifest,requested_month,as_of):
 rows=[]
 for p in (root/'data/product/vintages').glob('*/*/forecast.json'):
  r=json.loads(p.read_text())
  if not is_active(r['model']):continue
  if r['model_version']!=manifest['version'] and not manifest.get('adaptive_promotions'):continue
  if datetime.fromisoformat(r['as_of'])>datetime.fromisoformat(as_of):continue
  rows.append(r)
 chosen={}
 for r in sorted(rows,key=lambda r:r['as_of']):chosen[(r['target_month'],r['variant'],r['panel'],r['model'])]=r
 result=[]
 metrics={(r['variant'],r['panel'],r['name']):r['metrics'] for r in manifest['models']}
 for r in chosen.values():
  forecast_metrics=metrics
  if r['model_version']!=manifest['version']:
   old=json.loads((root/'models'/r['model_version']/'manifest.json').read_text())
   forecast_metrics={(c['variant'],c['panel'],c['name']):c['metrics'] for c in old['models']}
  directory=root/'data/product/vintages'/r['target_month']/r['forecast_id'][:20]
  contract=json.loads((directory/'features.json').read_text())
  fitted=next(c for c in (manifest if r['model_version']==manifest['version'] else old)['models'] if (c['variant'],c['panel'],c['name'])==(r['variant'],r['panel'],r['model']))
  attr=[];groups=[]
  p=directory/'shap.json'
  if p.exists():
   a=json.loads(p.read_text())
   attr=[dict(label=product_name(k.split('__',1)[1]),value=v) for k,v in sorted(a['product'].items(),key=lambda kv:abs(kv[1]),reverse=True)[:6]]
   groups=[dict(label=group_name(k),value=v) for k,v in sorted(a['grouped'].items(),key=lambda kv:abs(kv[1]),reverse=True)]
  result.append(dict(month=r['target_month'],month_label=month_name(r['target_month']),timing=r['variant'],panel=r['panel'],
   model=r['model'],label=model_name(r['model']),prediction=r['prediction_mom'],frozen_at=r['as_of'],
   model_version=r['model_version'],explanation=EXPLANATIONS[r['model']],products=attr,groups=groups,metrics=forecast_metrics[(r['variant'],r['panel'],r['model'])],
   forecast_id=r['forecast_id'],data_cutoff=r['data_cutoff'],status=r['status'],sources=contract['sources'],imputations=contract.get('imputations',{}),
   training_start=fitted['training_start'],training_end=fitted['training_end'],training_rows=fitted['training_rows']))
 months=sorted(set(r['month'] for r in result),reverse=True)
 actuals=[]
 actual_path=root/'data/registry/actuals.csv'
 if actual_path.exists():
  with actual_path.open() as f:
   for a in csv.DictReader(f):
    if datetime.fromisoformat(a['published_at'])<=datetime.fromisoformat(as_of) and datetime.fromisoformat(a['retrieved_at'])<=datetime.fromisoformat(as_of):
     actuals.append(dict(month=a['target_month'],label=month_name(a['target_month']),value=float(a['actual_mom_pct']),published_at=a['published_at'],source_url=a['source_url']))
 return dict(requested_month=requested_month,requested_label=month_name(requested_month),refreshed=as_of,
  latest_month=months[0] if months else None,months=[dict(value=m,label=month_name(m)) for m in months],
  current_available=any(r['month']==requested_month for r in result),timings=TIMINGS,timing_help=TIMING_HELP,forecasts=result,
  actuals=sorted(actuals,key=lambda a:(a['month'],a['published_at'])),schema_version=1)

# Three lowest validation MAEs across 115 common 11–20 full-panel months through August 2026.
HEADLINE_MODELS = ('sector_first', 'economic_ml_hybrid', 'ridge')


def ensemble_forecasts(rows):
    by_month = {}
    for row in rows:
        if row['model'] in HEADLINE_MODELS and row['panel'] == 'union' and row['timing'] == 'twentieth':
            by_month.setdefault(row['month'], {})[row['model']] = row
    forecasts = []
    for month, members in sorted(by_month.items(), reverse=True):
        if len(members) != len(HEADLINE_MODELS):
            continue
        prices = {model: members[model]['prediction'] for model in HEADLINE_MODELS}
        low, median, high = sorted(prices.values())
        forecasts.append(dict(month=month, prediction=median, low=low, high=high, members=prices,
                              frozen_at=max((r['frozen_at'] for r in members.values()), key=datetime.fromisoformat),
                              data_cutoff=max((r['data_cutoff'] for r in members.values()), key=datetime.fromisoformat)))
    return forecasts


def write_dashboard(root,manifest,requested_month,as_of):
 root=Path(root);data=build_data(root,manifest,requested_month,as_of)
 dashboard_config=root/'config/dashboard.json'
 live_url=json.loads(dashboard_config.read_text())['url'] if dashboard_config.exists() else None
 from .quality import write_quality_report
 bundle=root/json.loads((root/"config/product_pipeline.json").read_text())["bundle"]
 quality=write_quality_report(root,bundle,manifest,as_of)
 data["quality"]=quality
 state_path=root/'data/adaptive/state.json'
 state=json.loads(state_path.read_text()) if state_path.exists() else None
 data['adaptive']=dict(monitored_models=len(state['champions']),active_trials=sum(c['status']=='testing' for c in state['cycles'].values()),queued_refits=sum(c['status']=='requested' for c in state['cycles'].values())) if state else None
 forecasts = ensemble_forecasts(data['forecasts'])
 actuals = {r['month']: r for r in data['actuals']}
 record_months = {r["month"] for r in forecasts} | set(sorted(actuals)[-12:])
 headline = dict(requested_month=requested_month, refreshed=as_of,
                 forecasts=forecasts, actuals=[actuals[m] for m in sorted(record_months & actuals.keys())])
 lines = ['# China producer price forecast', '']
 if forecasts:
  current = forecasts[0]
  lines += [f"## {month_name(current['month'])} · {current['prediction']:+.2f}% month on month", '',
            f"Model range **{current['low']:+.2f}% to {current['high']:+.2f}%**.", '']
 if not forecasts or forecasts[0]['month'] < requested_month:
  lines += [f"{month_name(requested_month)} forecast pending the 11–20 price window.", '']
 if live_url:
  lines += [f"[Open the live dashboard]({live_url})", '']
 lines += ['| Month | Median | Model range | Official PPI | Error (pp) |','|---|---:|---:|---:|---:|']
 for r in forecasts:
  a = actuals.get(r['month'])
  actual = f"{a['value']:+.2f}%" if a else 'Pending'
  error = f"{r['prediction']-a['value']:+.2f}" if a else '—'
  lines.append(f"| {month_name(r['month'])} | {r['prediction']:+.2f}% | {r['low']:+.2f}% to {r['high']:+.2f}% | {actual} | {error} |")
 lines += ['', 'The headline is the median of sector-first regression, economic/ML hybrid and product ridge. These had the lowest mean absolute errors over 115 shared validation months. All three use the full product panel and compare days 11–20 with the same window a month earlier. The range spans their lowest and highest forecasts.',
           '', '[Model comparisons](model_comparisons.md) · [Survey benchmarks](survey_benchmarks.md) · [Historical accuracy](product_candidates.md)']
 for name in ('README.md','latest_nowcast.md','product_latest.md'):
  (root/'reports'/name).write_text('\n'.join(lines)+'\n')
 template=Path(__file__).with_name('dashboard_template.html').read_text()
 script=Path(__file__).with_name('dashboard_script.js').read_text()
 payload=json.dumps(headline, ensure_ascii=True, allow_nan=False).replace('<','\\u003c')
 (root/'reports/headline.json').write_text(payload+'\n')
 (root/'reports/dashboard_data.json').write_text(json.dumps(data,ensure_ascii=True,allow_nan=False,indent=2)+'\n')
 (root/'reports/dashboard.html').write_text(template.replace('__DASHBOARD_DATA__',payload).replace('__DASHBOARD_SCRIPT__',script))
 return data

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',default='.');p.add_argument('--target-month');p.add_argument('--as-of');args=p.parse_args()
 root=Path(args.root);bundle=root/json.loads((root/'config/product_pipeline.json').read_text())['bundle']
 manifest=json.loads((bundle/'manifest.json').read_text())
 now=datetime.now().astimezone()
 write_dashboard(root,manifest,args.target_month or now.strftime('%Y-%m'),args.as_of or now.isoformat())
