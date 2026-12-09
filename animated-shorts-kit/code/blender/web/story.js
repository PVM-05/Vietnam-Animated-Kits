export const FPS = 30, TOTAL = 1, XF = 0;
export const SHOTS = [{ id: 's', a: 0, b: 0, set: 's' }];
export const shotAt = () => SHOTS[0];
export const camAt = () => ({ pos: [0, 1.5, 4], look: [0, 1.5, 0], fov: 45, roll: 0 });
export const dofAt = () => ({ focus: 4, cinf: 0 });
export function actorsAt(f, T) {
  window._T = T;
  return [{
    x: 0, y: 0, z: 0, s: 1, key: '["tycoon2"]',
    draw: ({ g }) => {
      g.save(); g.translate(300, 945); g.scale(1.18, 1.18);
      window._T.rick(g, { outfit: 'suit', top: '#d4a11e', shirt: '#f8f5ee', hat: 'bowler', hatCol: '#2a262c' }, { expr: 'stern', L: 'hang', R: 'hip', headTilt: 0, look: 0 });
      g.restore();
    }
  }];
}
