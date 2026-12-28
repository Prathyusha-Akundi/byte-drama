import cv2, numpy as np, sys
d = sys.argv[1]
def load(n):
    a = cv2.imread(f'{d}/{n}.png', -1).astype(np.float32); h, w = a.shape[:2]
    y, x = np.mgrid[0:h, 0:w]; g = 62 - 26 * np.hypot(x / w - .5, y / h - .45)[..., None]
    k = a[..., 3:] / 255
    im = (a[..., :3] * k + g * (1 - k)).astype(np.uint8); cv2.imwrite(f'{d}/{n}.jpg', im); return im
if d.endswith('5'):                                                   # beside the reference: python sheet.py step5 reference-image
    from PIL import Image
    ref = np.array(Image.open(sys.argv[2]).convert('RGB'))[..., ::-1]
    fit = lambda a: cv2.resize(a, (round(a.shape[1] * 1100 / a.shape[0]), 1100), interpolation=cv2.INTER_AREA if a.shape[0] > 1100 else cv2.INTER_CUBIC)
    mine = lambda n: fit(cv2.imread(f'{d}/{n}.png')); join = lambda *a: np.hstack(a)
    cv2.imwrite(f'{d}/compare.jpg', join(fit(ref[17:659, 872:1235]), mine('portrait'), fit(ref[752:1044, 1351:1570])))
    cv2.imwrite(f'{d}/sheet.jpg', join(mine('threequarter'), mine('full'), fit(np.vstack([cv2.imread(f'{d}/{n}.png') for n in ('smiling', 'blink')]))))
    cv2.imwrite(f'{d}/closeups.jpg', join(mine('close'), mine('cloth'))); sys.exit()
row = lambda names: np.hstack([load(n) for n in names])
VIEWS = ('front', 'threequarter', 'side'); LOOKS = ('worried', 'lonely', 'steady', 'smiling')
if d.endswith('1'): rows = [['face_' + v for v in VIEWS], ['full_' + v for v in VIEWS]]; load('hand')
if d.endswith('2'):
    rows = [LOOKS, [n + '_34' for n in LOOKS]]
    cv2.imwrite(f'{d}/extras.jpg', row(('neutral', 'blink', 'speaking')))
if d.endswith('3'):
    rows = [['face_' + v for v in VIEWS + ('back',)]]
    cv2.imwrite(f'{d}/full.jpg', row(('full_front', 'full_back'))); cv2.imwrite(f'{d}/closeups.jpg', row(('close', 'worried')))
if d.endswith('4'):
    rows = [['face_front', 'face_threequarter', 'face_other']]
    cv2.imwrite(f'{d}/full.jpg', row(('full_front', 'full_threequarter', 'full_back'))); cv2.imwrite(f'{d}/closeups.jpg', row(('skin', 'cloth', 'wrist')))
cv2.imwrite(f'{d}/sheet.jpg', np.vstack([row(r) for r in rows]))
