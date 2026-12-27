#!/usr/bin/env python3
import os
import pty
import select
import sys
import time

user, password = sys.argv[1:3]
args = sys.argv[3:]
challenge_input = None
if args[:1] == ['--input']:
    challenge_input = args[1]
    args = args[2:]
command = ' '.join(args)
pid, master = pty.fork()
if pid == 0:
    os.execl('/bin/su', 'su', user, '-c', command)

deadline = time.monotonic() + 12
sent = False
sent_input = False
while time.monotonic() < deadline:
    ready, _, _ = select.select([master], [], [], 0.5)
    if not ready:
        continue
    try:
        chunk = os.read(master, 4096)
    except OSError:
        break
    if not chunk:
        break
    sys.stdout.buffer.write(chunk)
    sys.stdout.flush()
    if b'Password:' in chunk and not sent:
        os.write(master, password.encode() + b'\n')
        sent = True
    elif b'correct string' in chunk and challenge_input is not None and not sent_input:
        os.write(master, challenge_input.encode() + b'\n')
        sent_input = True
os.close(master)
