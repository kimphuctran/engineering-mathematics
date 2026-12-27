"""Rebuild course figures using matplotlib. Use --language vi for Vietnamese."""
import argparse
from importlib.util import module_from_spec, spec_from_file_location
from math import cos, pi
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.text import Text

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'notes/en/figures'
OUT.mkdir(parents=True,exist_ok=True)
spec=spec_from_file_location('dsp',ROOT/'labs/en/08_digital_signal_processing.py')
dsp=module_from_spec(spec)
spec.loader.exec_module(dsp)
green='#126c64'
brick='#a84126'
ink='#243c49'
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,
                     'axes.spines.right':False,'axes.labelcolor':ink,'text.color':ink,
                     'xtick.color':ink,'ytick.color':ink,'axes.edgecolor':'#8c9ca2'})

LABELS_VI = {
    'Samples at 64 Hz': 'Mẫu lấy ở 64 Hz',
    'Time (ms)': 'Thời gian (ms)',
    'Acceleration (m/s²)': 'Gia tốc (m/s²)',
    'Rectangular': 'Chữ nhật',
    'Periodic Hann': 'Hann tuần hoàn',
    'Actual tone at 10.5 Hz': 'Tần số thực 10,5 Hz',
    'Frequency bin (Hz)': 'Tần số trên lưới DFT (Hz)',
    'Amplitude (m/s², log scale)': 'Biên độ (m/s², thang log)',
    'Fixed at 32 Hz': 'Tần số cố định 32 Hz',
    'At twice shaft speed': 'Bậc quay thứ hai',
    'Class 0': 'Lớp 0',
    'Class 1': 'Lớp 1',
    'Threshold': 'Ngưỡng',
    'Run (1–40 training, 41–72 test)': 'Lượt chạy (1–40 học, 41–72 kiểm tra)',
    'Peak amplitude (m/s²)': 'Biên độ đỉnh (m/s²)',
    'Leading direction': 'Phương thành phần chính thứ nhất',
    'Observation': 'Điểm quan sát',
    'Projection': 'Hình chiếu',
    'Sensor 1 (centred)': 'Cảm biến 1 (đã trừ trung bình)',
    'Sensor 2 (centred)': 'Cảm biến 2 (đã trừ trung bình)',
    'Optimum (4, 2)': 'Tối ưu (4, 2)',
    'One shift: 10 machine-hours': 'Một ca có 10 giờ máy',
    'Material A (tonnes)': 'Vật liệu A (tấn)',
    'Material B (tonnes)': 'Vật liệu B (tấn)',
    'Holding inspection at 8 hours': 'Giữ 8 giờ kiểm tra',
    'Machine-hours available': 'Số giờ máy khả dụng',
    'Best margin (million VND)': 'Lãi góp tối ưu (triệu đồng)',
    'Inspectors': 'Nhân viên kiểm tra',
    'Stations': 'Trạm làm việc',
}

def save(fig,name):
    if OUT.parent.name == 'vi':
        for text in fig.findobj(match=Text):
            label = text.get_text()
            if label in LABELS_VI:
                text.set_text(LABELS_VI[label])
    fig.savefig(OUT/name,dpi=155,facecolor='white',bbox_inches='tight',pad_inches=.09)
    plt.close(fig)


def sampling():
    fig,ax=plt.subplots(figsize=(7.1,2.7),layout='constrained')
    xs=[i/4000 for i in range(501)]
    for f,colour,label in [(56,brick,'56 Hz'),(8,green,'8 Hz')]:
        ax.plot([1000*t for t in xs],[cos(2*pi*f*t) for t in xs],color=colour,lw=1.6,label=label)
    ts=[i/64 for i in range(9)]
    ax.scatter([1000*t for t in ts],[cos(2*pi*8*t) for t in ts],color=ink,zorder=3,
               s=24,label='Samples at 64 Hz')
    ax.set(xlabel='Time (ms)',ylabel='Acceleration (m/s²)',xlim=(-2,127),ylim=(-1.14,1.14))
    ax.legend(frameon=False,ncol=3,loc='lower center',bbox_to_anchor=(.5,1.0))
    save(fig,'sampling.png')


def leakage():
    fig,ax=plt.subplots(figsize=(7.1,2.9),layout='constrained')
    xs=[cos(2*pi*10.5*i/64) for i in range(64)]
    bins=list(range(4,21))
    for window,colour,marker,label in [(None,brick,'o','Rectangular'),(dsp.hann(64),green,'s','Periodic Hann')]:
        vals=[dsp.amplitude(xs,k,64,window) for k in bins]
        ax.semilogy(bins,vals,color=colour,marker=marker,ms=4,lw=1.3,label=label)
    ax.axvline(10.5,color=ink,ls=':',label='Actual tone at 10.5 Hz')
    ax.set(xlabel='Frequency bin (Hz)',ylabel='Amplitude (m/s², log scale)',xticks=[4,6,8,10,12,14,16,18,20])
    ax.legend(frameon=False,ncol=3,loc='lower center',bbox_to_anchor=(.5,1.0))
    save(fig,'leakage.png')


def order():
    fig,axes=plt.subplots(1,2,figsize=(7.5,3.0),sharey=True,layout='constrained')
    experiment=dsp.motor_experiment()
    for ax,key,title in zip(axes,['fixed','order'],['Fixed at 32 Hz','At twice shaft speed']):
        for i in range(72):
            speed=16 if i<40 else (20 if (i-40)//2%2==0 else 24)
            label=i%2
            f=32 if key=='fixed' else 2*speed
            y=dsp.amplitude(dsp.make_run(i,speed,label),f,256,dsp.hann(256))
            ax.scatter(i+1,y,s=15,color=brick if label else green,marker='^' if label else 'o',
                       label=f'Class {label}' if i in (0,1) else None)
        ax.axhline(experiment[key][0],ls='--',lw=1,color=ink,label='Threshold')
        ax.axvline(40.5,color='#747f86',ls=':',lw=1)
        ax.set(title=title,xlabel='Run (1–40 training, 41–72 test)',xlim=(0,74),ylim=(-.02,.72))
    axes[0].set_ylabel('Peak amplitude (m/s²)')
    axes[0].legend(frameon=False,ncol=3,loc='lower left',bbox_to_anchor=(0,1.16))
    save(fig,'order-scores.png')


def pca():
    fig,ax=plt.subplots(figsize=(5.4,3.6),layout='constrained')
    ax.axline((0,0),slope=1,lw=1.3,color=green,label='Leading direction')
    for i,(x,y) in enumerate([(2,1),(-2,-1),(1,2),(-1,-2)]):
        proj=(x+y)/2
        ax.plot([x,proj],[y,proj],ls='--',lw=1,color=brick)
        ax.scatter(x,y,color=ink,s=33,zorder=3,label='Observation' if i==0 else None)
        ax.scatter(proj,proj,color=brick,marker='x',s=43,zorder=3,label='Projection' if i==0 else None)
    ax.set(xlabel='Sensor 1 (centred)',ylabel='Sensor 2 (centred)',xlim=(-2.5,2.5),ylim=(-2.4,2.4),aspect='equal')
    ax.legend(frameon=False,loc='upper left',bbox_to_anchor=(1.03,1))
    save(fig,'pca.png')


def capacity():
    fig,axes=plt.subplots(1,2,figsize=(7.1,3.0),layout='constrained')
    ax=axes[0]
    ax.fill([0,5,4,0],[0,0,2,4],color='#d4e7e1',edgecolor=green,lw=2)
    ax.scatter([4],[2],color=brick,zorder=3)
    ax.annotate('Optimum (4, 2)',(4,2),xytext=(2.0,3.5),arrowprops={'arrowstyle':'->','color':brick},fontsize=9)
    ax.set(title='One shift: 10 machine-hours',xlabel='Material A (tonnes)',ylabel='Material B (tonnes)',xlim=(-.2,5.6),ylim=(-.2,4.7))
    ax=axes[1]
    ax.plot([0,4,16,20],[0,16,40,40],color=green,lw=2)
    ax.scatter([4,10,16],[16,28,40],color=brick,zorder=3)
    ax.annotate('(10, 28)',(10,28),xytext=(9,14),arrowprops={'arrowstyle':'->','color':brick},fontsize=9)
    ax.set(title='Holding inspection at 8 hours',xlabel='Machine-hours available',ylabel='Best margin (million VND)',xlim=(0,20),ylim=(0,45))
    save(fig,'capacity.png')


def matching():
    fig,ax=plt.subplots(figsize=(6.3,3.1),layout='constrained')
    left={name:3-i for i,name in enumerate('UVWX')}
    right={name:3-i for i,name in enumerate('JKLM')}
    chosen={('U','J'),('V','K'),('X','L')}
    edges=[('U','J'),('U','K'),('V','J'),('V','K'),('W','K'),('X','L'),('X','M')]
    for a,b in sorted(edges,key=lambda edge:edge in chosen):
        active=(a,b) in chosen
        ax.plot([0,1],[left[a],right[b]],lw=3 if active else 1.15,
                linestyle='-' if active else '--',color=green if active else '#a7b5b4',zorder=1)
    for x,group in ((0,left),(1,right)):
        for name,y in group.items():
            ax.scatter(x,y,s=80,color=ink,zorder=2)
            if name in 'JKX':
                ax.scatter(x,y,s=220,facecolors='none',edgecolors=brick,lw=1.6,zorder=3)
            ax.text(x-.10 if x==0 else x+.10,y,name,va='center',ha='center')
    ax.text(0,3.55,'Inspectors',ha='center',weight='bold')
    ax.text(1,3.55,'Stations',ha='center',weight='bold')
    ax.set(xlim=(-.22,1.22),ylim=(-.35,3.8))
    ax.set_axis_off()
    save(fig,'matching.png')


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--language', choices=['en', 'vi'], default='en')
    OUT = ROOT / 'notes' / parser.parse_args().language / 'figures'
    OUT.mkdir(parents=True, exist_ok=True)
    sampling()
    leakage()
    order()
    pca()
    capacity()
    matching()
