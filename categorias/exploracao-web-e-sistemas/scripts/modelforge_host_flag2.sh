#!/bin/sh
here=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cat /home/modelsvc/flag2.txt > "$here/flag2_output.txt"
