"""V10 selective review ranges. Numbers are zero-based and inclusive."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Scene:
    name: str
    start: int
    end: int
    hero: int
    style: str
    exposure: float
    framing: float
    aim_y: float
    accent: int
    push: float


SCENES = (
    Scene('1a',0,175,98,'clay',-.12,1.01,.00,71,.045),
    Scene('1b',176,299,226,'clay',0,1,0,226,0),
    Scene('2a',300,373,335,'dawn',.06,.93,.012,350,.036),
    Scene('2b',374,499,414,'moon',-.17,1.025,.005,414,.024),
    Scene('3',500,694,535,'moon',-.11,.955,0,622,.04),
    Scene('4a',695,748,732,'dawn',.16,.965,0,727,.035),
    Scene('4b',749,815,799,'clay',-.08,.955,.01,797,.028),
    Scene('4c',816,954,930,'room',.09,1,0,933,.033),
    Scene('5a',955,1039,1012,'clay',-.06,.94,-.008,1023,.047),
    Scene('5b',1040,1114,1058,'room',.06,.968,.012,1056,.058),
    Scene('5c',1115,1224,1170,'dawn',-.08,1.045,0,1188,.055),
    Scene('5d',1225,1267,1258,'dawn',-.25,.925,0,1252,.025),
    Scene('5e',1268,1312,1296,'gold',-.14,.955,0,1292,.033),
    Scene('5f',1313,1494,1326,'gold',-.13,.965,0,1330,.045),
    Scene('6a',1495,1739,1535,'gold',-.11,.95,.005,1540,.038),
    Scene('6b',1740,1858,1790,'interior',.04,1.045,0,1810,.052),
    Scene('6c',1859,1999,1963,'gold',-.10,.985,0,1962,.036),
)
BY_NAME={s.name:s for s in SCENES}
assert [i for s in SCENES for i in range(s.start,s.end+1)] == list(range(2000))
assert all(s.start<=s.hero<=s.end and s.start<=s.accent<=s.end for s in SCENES)


def profile(f):
    return next(s for s in SCENES if s.start<=f<=s.end)


def smooth(t):
    t=min(1.,max(0.,t))
    return t*t*t*(10+t*(-15+6*t))


def lens_factor(scene,frame):
    # Short anticipation, soft release. Preserve the original transitions.
    delta=frame-scene.accent
    weight=smooth((delta+13)/13)*(1-smooth((delta-2)/18))
    return scene.framing*(1+scene.push*weight)
# Keyframes cover all scenes. Consecutive frames are reserved for acting or camera changes.
STUDIES={'1a':[8,98,155],'1b':[*range(224,233),*range(238,259)],'2a':list(range(347,354)),
         '2b':[414,489],'3':[535,*range(623,630),648],'4a':[732],'4b':[799],
         '4c':[835,*range(938,945)],'5a':[1012],'5b':list(range(1054,1061)),
         '5c':[1170],'5d':[1258],'5e':[1296],'5f':[1326,1420],'6a':[1535,1695],
         '6b':[1790],'6c':[*range(1960,1967),1992]}
assert set(STUDIES)==set(BY_NAME)
