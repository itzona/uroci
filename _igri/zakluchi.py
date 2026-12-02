#!/usr/bin/env python3
"""Заключва / отключва списъка с игри в igri/index.html с ПИН.

Списъкът (карти с връзки към игрите) се пази в страницата само шифрован (PBKDF2-SHA256 + AES-GCM),
затова връзките не се виждат в кода ѝ. Браузърът го дешифрира, когато се въведе верният ПИН.
ПИН-ът и отключеният списък НЕ се пазят в хранилището (то е публично).

  python3 _igri/zakluchi.py otkluchi ПИН > /tmp/spisak.html     # извади списъка за редакция
  python3 _igri/zakluchi.py zakluchi ПИН /tmp/spisak.html       # шифровай го обратно в страницата
  python3 _igri/zakluchi.py zakluchi НОВ_ПИН /tmp/spisak.html   # същото – и така се сменя ПИН-ът
"""
import base64, json, os, re, sys
from hashlib import pbkdf2_hmac
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

PAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'igri', 'index.html')
ITER = 300000
RX = re.compile(r'(<script type="application/json" id="igri-data">)(.*?)(</script>)', re.S)
b64, unb64 = (lambda b: base64.b64encode(b).decode()), base64.b64decode


def key(pin, salt):
    return pbkdf2_hmac('sha256', pin.encode(), salt, ITER, 32)


def zakluchi(pin, src):
    html = open(src, encoding='utf-8').read().strip()
    salt, iv = os.urandom(16), os.urandom(12)
    ct = AESGCM(key(pin, salt)).encrypt(iv, html.encode('utf-8'), None)
    data = json.dumps({'i': ITER, 's': b64(salt), 'v': b64(iv), 'c': b64(ct)})
    page = open(PAGE, encoding='utf-8').read()
    page, n = RX.subn(lambda m: m.group(1) + data + m.group(3), page)
    if n != 1:
        sys.exit('Не намерих <script id="igri-data"> в igri/index.html')
    open(PAGE, 'w', encoding='utf-8').write(page)
    print('Заключено.', file=sys.stderr)


def otkluchi(pin):
    m = RX.search(open(PAGE, encoding='utf-8').read())
    d = json.loads(m.group(2))
    k = pbkdf2_hmac('sha256', pin.encode(), unb64(d['s']), d['i'], 32)
    sys.stdout.write(AESGCM(k).decrypt(unb64(d['v']), unb64(d['c']), None).decode('utf-8') + '\n')


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == 'otkluchi':
        otkluchi(sys.argv[2])
    elif len(sys.argv) == 4 and sys.argv[1] == 'zakluchi':
        zakluchi(sys.argv[2], sys.argv[3])
    else:
        sys.exit(__doc__)
