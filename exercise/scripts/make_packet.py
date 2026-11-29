# Licence. MIT License.
#
# Copyright (c) 2026 Roger Cooperman; A.E. Petrunina V.V.
#
# Permission is herebygranted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the “Software”), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or sub‐tantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED,
# INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE
# AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM,
# DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE   SOFTWARE.
#
# Previously released W2 materials retain their own attribution.

"""Assemble the independent check-only packet from the statement-locked Lean sources."""
import argparse
from pathlib import Path
from formal_audit import declarations,make_packet

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',type=Path,help='write exact packet bytes here; default is standard output')
    a=ap.parse_args()
    names,parts=declarations()
    packet=make_packet(names,parts)
    if a.out:a.out.write_bytes(packet.encode())
    else:
        import sys
        sys.stdout.buffer.write(packet.encode())
if __name__=='__main__':main()
