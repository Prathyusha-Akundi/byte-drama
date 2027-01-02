"""The people around her, able to stand -> crowd/*.blend.  blender -b --factory-startup -P crowd.py -- [name ...]
Made from the people already in engine/papercut/people.py, on the lead's standing skeleton. Muted colours; only the friend is teal. A test: nothing in engine/ or assets/ is changed."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from body import *
WHO = dict(
    aunty=dict(PEOPLE['char_amma'], skin='friend', style='bun', width=1.12, jaw=1.12, top='plum' if 'plum' in PAPERS else 'olive', sari=('cafe_low', 'mustard')),      # says it first and says it last
    aunty2=dict(PEOPLE['char_dadi'], hair='hair', style='plait', sari=('faint', 'olive')),
    uncle=dict(PEOPLE['char_manager']),
    friend=dict(PEOPLE['char_friend']),
    man=dict(PEOPLE['char_student_c'], top='plain', collar='plain'),
    boy=dict(PEOPLE['char_student_a'], top='cafe_low', collar='cafe_low', glasses=1),
    colleague=dict(PEOPLE['char_colleague']),
    girl=dict(PEOPLE['char_student_b']))


class Extra(Standing):
    def legs(s):
        super().legs()
        if not s.k.get('sari'): return
        def skirt():                                     # a pleated cone from the waist to the ankles
            n = 18; vs = [V(((.150 + .05 * k / 3) * (1 + .045 * (i % 2) * (k > 0)) * cos(2 * pi * i / n), (.118 + .055 * k / 3) * (1 + .06 * (i % 2) * (k > 0)) * sin(2 * pi * i / n), z)) for k, z in enumerate((.13, -.20, -.55, FLOOR + .05)) for i in range(n)]
            sheet('skirt', vs, [(k * n + i, k * n + (i + 1) % n, k * n + n + (i + 1) % n, k * n + n + i) for k in range(3) for i in range(n)], s.k['sari'][0], thick=.003)
            b = vs[3 * n:]; sheet('hem', [v * 1.01 + V((0, 0, -.006)) for v in b] + [V((v.x * 1.005, v.y * 1.005, v.z + .05)) for v in b], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], s.k['sari'][1], thick=.002)
        s.on('hips', skirt)


if __name__ == '__main__':
    os.makedirs(f'{TEST}/crowd', exist_ok=True)
    for name in sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else WHO: path = f'{TEST}/crowd/{name}.blend'; start(path); Extra(name, WHO[name]); save(path)
