"""Pose layers evaluated in local space before the V9 contact solver."""
import math


def smooth(frame, start, end):
    t=max(0.,min(1.,(frame-start)/(end-start)))
    return t*t*(3-2*t)


def shift(frame):
    # Move the load over the left boot before releasing the right foot.
    load=smooth(frame,76,85)-smooth(frame,92,104)
    phase=max(0.,min(1.,(frame-84)/9))
    plant=smooth(frame,84,93)
    lift=math.sin(math.pi*phase)**2
    settle=smooth(frame,91,95)-smooth(frame,95,102)
    rest=smooth(frame,86,102)
    return load,plant,lift,settle,rest


def pose(frame,kw):
    f=frame
    def add(key,x=0.,y=0.,z=0.):
        a,b,c=kw.get(key,(0.,0.,0.))
        kw[key]=(a+x,b+y,c+z)
    if f<44:
        # Let the shoulders lead the swing, then absorb the stop in the knees.
        def swing(i):
            return smooth(i,-7,-3)-smooth(i,-3,0)
        def hit(i):
            return smooth(i,-2,1)-smooth(i,1,7)
        prep=sum(swing(f-k) for k in (8,25))
        force=sum(hit(f-k) for k in (8,25))
        trail=sum(hit(f-k-2) for k in (8,25))
        add('hip_rot',.075*force,.09*prep-.083*force,.24*prep-.21*force)
        add('hip_offset',.032*prep-.047*force,0,-.043*force)
        add('head_rot',-.07*trail,.134*force-.087*trail,-.19*prep+.14*trail)
        add('helmet_rot',0,.076*(trail-force))
        kw['knee_pole_l']=(-.46-.45*force,-.86,.04)
        kw['knee_pole_r']=(.49+.29*prep,-.83,.05)
        return
    if f<76:return
    load,plant,lift,settle,rest=shift(f)
    glance=smooth(f,77,84)-smooth(f,86,98)
    turn=smooth(f,100,110)-smooth(f,112,130)
    relax=smooth(f,95,106)-smooth(f,106,117)
    breath=math.sin((f-96)*.176)*rest
    add('hip_offset',-.122*load+.131*rest+.012*breath,-.027*rest,
        -.063*load+.039*lift-.059*settle-.031*rest)
    add('hip_rot',.079*rest,.126*load+.134*rest+.025*breath,-.15*rest+.073*turn)
    add('head_rot',-.101*glance+.043*rest,.132*rest-.09*load+.065*relax,
        -.36*glance+.18*rest-.33*turn)
    add('head_offset',.024*relax,0,-.022*settle)
    add('helmet_rot',0,-.062*settle+.038*lift,.049*turn)
    add('helmet_offset',z=.018*lift+.013*settle)
    sx,sy,sz=kw['hip_scale']
    k=1-.049*load+.043*lift-.054*settle+.015*breath
    kw['hip_scale']=(sx/math.sqrt(k),sy/math.sqrt(k),sz*k)
    add('foot_r_local',.147*plant,.067*plant,.163*lift)
    kw['toe_r_vec']=(.125+.021*plant,-.032,.057*lift)
    kw['knee_pole_r']=(.43+.71*lift,-.85,.075)
    kw['knee_pole_l']=(-.42-.34*load,-.89,.08)
    kw['elbow_pole_r']=(.42+.41*rest,-.65,-.39-.14*settle)
    kw['elbow_pole_l']=(-.38-.29*load,-.66,-.37)
