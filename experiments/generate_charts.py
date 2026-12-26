import json
import os
from pathlib import Path
os.environ.setdefault('MPLCONFIGDIR', str(Path(__file__).resolve().parent / 'scratch/matplotlib'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd

def generate(out):
    frames = [pd.read_csv(p) for p in sorted((out/'raw_results').glob('*.csv'))]
    data = pd.concat(frames,ignore_index=True)
    folder = out/'figures'
    folder.mkdir(parents=True,exist_ok=True)
    plt.rcParams.update({'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'white','axes.labelcolor':'#18334c'})
    def save(name,title,ylabel):
        plt.title(title,loc='left',pad=16)
        plt.ylabel(ylabel)
        plt.gcf().text(.02,.015,'DT151 | SYNTHETIC / SCRIPTED | not human study',fontsize=8,color='#586c7c')
        plt.tight_layout(rect=(0,.04,1,1))
        plt.savefig(folder/f'{name}.png',dpi=160)
        plt.close()
    plt.figure(figsize=(7,4))
    data.groupby('variant')['input_completeness'].mean().plot.bar(color=['#18334c','#07818a'],rot=0)
    plt.ylim(0,1.1)
    save('completeness_ab','Input completeness: identical paired payloads','Valid weighted proportion (0-1)')
    plt.figure(figsize=(7,4))
    values = data.loc[data.variant=='B','feedback_seconds'].dropna()
    plt.hist(values,bins=25,color='#07818a')
    plt.xlabel('Seconds; immediate scripted analyst (A: not applicable)')
    save('feedback_distribution','B: time to scripted meaningful feedback','Accepted reports')
    plt.figure(figsize=(7,4))
    data[data.variant=='A'].groupby('category').size().plot.bar(color='#18334c',rot=25)
    save('category_distribution','Synthetic scenarios, counted once per pair','Events across three seeds')
    plt.figure(figsize=(7,4))
    data.groupby(['variant','status']).size().unstack(fill_value=0).plot.bar(ax=plt.gca(),color=['#b3cad4','#07818a'],rot=0)
    save('status_distribution','Final technical workflow states','Attempts')
    plt.figure(figsize=(7,4))
    data.groupby(['seed','variant'])['input_completeness'].mean().unstack().plot(ax=plt.gca(),marker='o',color=['#18334c','#07818a'])
    plt.ylim(.85,1)
    save('stability_across_seeds','Seed stability (overlapping A/B lines)','Input completeness')
    plt.figure(figsize=(7,4))
    data.groupby('variant')[['system_error','validation_rejected']].mean().plot.bar(ax=plt.gca(),rot=0,color=['#18334c','#07818a'])
    plt.ylim(0,1)
    save('error_rate','Validation rejection is not a system error','Fraction of attempts')
    data.to_csv(out/'processed_results/all_events.csv',index=False)
