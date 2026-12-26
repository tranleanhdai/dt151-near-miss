import json
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parent.parent
one = pd.read_csv(ROOT/'experiments/processed_results/all_events.csv')
two = pd.read_csv(ROOT/'experiments/reproduction/processed_results/all_events.csv')
keys = ['seed','variant','event_id']
stable = ['input_completeness','field_validity','expected_valid','accepted','system_error','validation_rejected','accepted_completeness','feedback_state','lookup_success','category_match','category','status']
one = one.sort_values(keys).reset_index(drop=True)
two = two.sort_values(keys).reset_index(drop=True)
pd.testing.assert_frame_equal(one[keys+stable],two[keys+stable])
result = {'status':'passed','rows_compared':len(one),'seed_variant_runs':6,'compared_fields':keys+stable,'excluded_non_deterministic_fields':['created_at','feedback_at','feedback_seconds','submit_ms','runtime','tokens','UUIDs'],'interpretation':'Same functional outputs in independent fresh SQLite runs; timing is not expected byte-identical.'}
(ROOT/'docs/reproducibility-verification.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(f'Reproducibility passed: {len(one)} rows across six paired seed/variant runs.')
