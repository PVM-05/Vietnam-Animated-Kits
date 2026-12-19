"""Deterministic local Foley. Generated once per cue preset at 48 kHz."""
import wave
from pathlib import Path
import os
import tempfile

DURATIONS = dict(rain=8, surf=8, thunder=3, splash=.72, pour=1.6, whoosh=.48,
                 step=.18, thud=.33, crack=.21, creak=.7, pop=.15, ding=1.3,
                 crash=1.7, wind=8, rumble=3, swish=.23, clack=.16, boing=.48,
                 glug=.23, rip=.36, laugh=.68)


def synth(name, folder, seed=42):
    import numpy as np
    if name not in DURATIONS:
        raise ValueError(f"Unknown synth effect {name}")
    folder=Path(folder)
    folder.mkdir(parents=True,exist_ok=True)
    dest=folder/f"{name}_{int(seed)}_v1.wav"
    if dest.exists():
        return dest
    sr=48000
    d=DURATIONS[name]
    t=np.arange(round(sr*d))/sr
    rng=np.random.default_rng(int(seed))
    n=rng.normal(size=len(t))
    def low(size):
        return np.convolve(n,np.ones(size)/np.sqrt(size),'same')
    def tone(freq):
        return np.sin(2*np.pi*np.cumsum(np.broadcast_to(freq,t.shape))/sr)
    def decay(seconds):
        return np.exp(-t/seconds)
    airy=n-low(7)/np.sqrt(7)
    if name in ('rain','surf','wind'):
        slow=(1+.36*np.sin(t*np.pi)+.22*np.sin(1.75*np.pi*t))
        x={'rain':airy*.55+low(9)*.5,'surf':low(34)+.21*n,'wind':low(165)}[name]*slow
    elif name in ('thunder','rumble','crash'):
        x=(low(420)+low(112)*.45+tone(44-t*4)*.35)*decay(d*.45)
        if name!='rumble':
            x+=(n+low(16))*decay(.085 if name=='thunder' else .38)
    elif name in ('splash','pour','glug'):
        x=(.32*airy+low(18))*(decay(.16) if name=='splash' else .11)
        for at in np.arange(0,d*.82,.115):
            u=np.maximum(t-at,0)
            x+=np.sin(2*np.pi*(rng.uniform(135,400)*u+670*u*u))*np.exp(-u/.032)
    elif name in ('whoosh','swish'):
        x=(low(25)+n*.22)*np.sin(np.pi*t/d)**3
    elif name in ('step','thud','clack','crack','rip'):
        f={'step':115,'thud':70,'clack':690,'crack':1250,'rip':370}[name]
        x=(tone(f*(1+.72*decay(.035)))+low(20)*.65)*decay(d*.24)+airy*decay(.016)
        if name=='rip':
            x+=n*(.55+.45*tone(48))*decay(.25)
    elif name=='creak':
        x=tone(380+100*tone(3)+30*tone(38))*(.6+.4*tone(28))*decay(.4)
    elif name=='laugh':
        x=(tone(215+65*tone(5))+tone(430+130*tone(5))*.35)*np.maximum(0,tone(5))
    else:
        freq={'pop':520+2100*t,'ding':1130,'boing':230+115*tone(9)*decay(.28)}[name]
        x=(tone(freq)+.28*tone(2.015*freq))*decay(d*.26)
    x*=np.minimum(1,t/.003)*np.clip((d-t)/.015,0,1)
    pcm=(x*29500/max(1e-6,np.max(abs(x)))).astype('<i2')
    with tempfile.NamedTemporaryFile(dir=folder,delete=False) as temp:
        with wave.open(temp,'wb') as wav:
            wav.setparams((1,2,sr,len(pcm),'NONE',''))
            wav.writeframes(pcm.tobytes())
    os.replace(temp.name,dest)
    return dest
