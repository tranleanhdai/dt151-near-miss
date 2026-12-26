import itertools
import json
import numpy as np
from scipy import stats

def paired_seed_analysis(summaries):
    output = {'unit': 'paired seed-level technical runs; n=3; no human inference', 'metrics': {}}
    for metric in ['input_completeness_mean', 'system_error_rate', 'runtime_seconds']:
        seeds = sorted({r['seed'] for r in summaries})
        differences = np.array([next(r[metric] for r in summaries if r['seed']==s and r['variant']=='B') - next(r[metric] for r in summaries if r['seed']==s and r['variant']=='A') for s in seeds])
        mean, sd = float(differences.mean()), float(differences.std(ddof=1))
        if sd == 0:
            ci = [mean, mean]
            effect = None
            p = 1.0 if mean == 0 else None
        else:
            margin = float(stats.t.ppf(.975,len(seeds)-1)*sd/np.sqrt(len(seeds)))
            ci = [mean-margin,mean+margin]
            effect = mean/sd
            # Exact two-sided sign-flip reference; only 8 assignments with 3 seeds.
            null = [abs(float(np.mean(differences*np.array(signs)))) for signs in itertools.product([-1,1],repeat=len(seeds))]
            p = sum(x >= abs(mean)-1e-12 for x in null)/len(null)
        output['metrics'][metric] = {'n_seed_pairs':len(seeds),'difference_B_minus_A':mean,'differences':differences.tolist(),'paired_t_95_ci_descriptive':ci,'cohen_dz':effect,'exact_sign_flip_p':p,'interpretation':'Exploratory technical repetitions only. Zero variance CI is degenerate, not certainty about users.'}
    return output
