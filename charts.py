from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

out = Path('figures')
colors = ['#13736D','#777580','#B53F22']
names = ['Положительные','Нейтральные','Отрицательные']
ink = '#193449'
plt.rcParams.update({'font.size':11,'axes.spines.top':False, 'axes.spines.right':False,
                     'axes.spines.left':False,'axes.spines.bottom':False,'axes.titleweight':'bold',
                     'text.color':ink, 'xtick.color':ink, 'ytick.color':ink,'axes.labelcolor':ink})

def finish(fig, name):
    out.mkdir(exist_ok=True)
    fig.tight_layout(pad=1.3)
    fig.savefig(out / (name + '.png'), dpi=155, facecolor='white')
    plt.show()
    plt.close(fig)

def number(x):
    return f'{x:.1f}'.replace('.', ',')

def compare_shares(table,title,filename):
    fig, ax = plt.subplots(figsize=(10, 1.9 + .38*len(table)))
    y = np.arange(len(table))
    ax.hlines(y,table.Good,table.Bad,color='#BCCBD2',lw=3)
    for col,c,label in [('Good',colors[0],names[0]),('Bad',colors[2],names[2])]:
        ax.scatter(table[col],y,s=62,color=c,label=label,zorder=3)
    for i,val in enumerate(table.Bad):
        ax.text(val + table.Bad.max()*.026,i,number(val),va='center',color=colors[2])
    ax.set(yticks=y,yticklabels=table.index,xlim=(-.12,table.Bad.max()*1.15),
           xlabel='Доля рецензий, %')
    ax.set_title(title, loc='left',pad=14)
    ax.tick_params(length=0)
    ax.invert_yaxis()
    ax.legend(loc='upper center',bbox_to_anchor=(.5,-.15),ncol=2,frameon=False)
    finish(fig,filename)


def passages(distribution):
    fig, ax = plt.subplots(figsize=(10,3.8))
    labels = ['Только прямая','Только косвенная','Обе в одном фрагменте','Спорные случаи','Без критики']
    bars = ax.barh(labels,distribution,color=[colors[2],colors[0],ink,'#B18A4E','#8995A0'],height=.63)
    ax.bar_label(bars,padding=6)
    ax.set(xlim=(0,43),xticks=[])
    ax.tick_params(length=0)
    ax.invert_yaxis()
    ax.set_title('Как выражено недовольство в 150 фрагментах',loc='left',pad=12)
    finish(fig,'passages')


def frequency(summary):
    fig, axes = plt.subplots(1,2,figsize=(11,3.25), sharey=True)
    for ax, col, title, unit in zip(axes, summary.columns[-2:],
            ['Тексты с вопросами','Вопросы на 10 тыс. слов'], [' %','']):
        bars = ax.barh(names, summary[col], color=colors, height=.56)
        ax.bar_label(bars, labels=[number(x)+unit for x in summary[col]], padding=6)
        ax.set(xlim=(0,85),xticks=[])
        ax.set_title(title, loc='left', pad=12)
        ax.tick_params(length=0)
    axes[0].invert_yaxis()
    finish(fig, 'frequency')


def markers(effects):
    fig, ax = plt.subplots(figsize=(10,4))
    ax.axvline(0,color=ink,lw=1)
    largest = effects['Δ'].idxmax()
    for i,(m,r) in enumerate(effects.iterrows()):
        color = colors[2] if m == largest else '#59758A'
        ax.plot([r['низ'],r['верх']],[i,i],lw=3,color=color,solid_capstyle='round')
        ax.scatter(r['Δ'],i,color=color,s=88,edgecolor='white',zorder=3)
        ax.text(5.9,i, f"{r['Δ']:+.2f}".replace('.',','), va='center',color=color,weight='bold')
    ax.set(yticks=range(len(effects)),yticklabels=effects.index,xlim=(-3.8,6.9),xticks=range(-3,6),
           xlabel='Разница в п. п. (отрицательные минус положительные), 95%-е интервалы')
    ax.set_title('Как меняется доля маркера среди вопросов?',loc='left',pad=14)
    ax.invert_yaxis()
    ax.tick_params(length=0)
    finish(fig,'markers')


def functions(tab):
    fig, ax = plt.subplots(figsize=(10,2.9))
    base = np.zeros(2)
    for role,color in zip(tab.columns,[colors[2],'#E3CA92',colors[0]]):
        values = tab[role].to_numpy()
        bars = ax.barh([names[0],names[2]],values,left=base,color=color,label=role,height=.56)
        ax.bar_label(bars,label_type='center',color=ink if role=='спорно' else 'white',weight='bold')
        base += values
    ax.set_title('В скольких вопросах есть критика фильма? По 79 в группе',loc='left',pad=12)
    ax.set(xticks=[],xlim=(0,tab.sum(axis=1).max()))
    ax.tick_params(length=0)
    ax.invert_yaxis()
    ax.legend(loc='upper center',bbox_to_anchor=(.5,-.02),ncol=3,frameon=False)
    finish(fig,'functions')
