#!/usr/bin/env python3
"""Convert memory page counts to bytes and MiB for Linux diagnostics"""
import json
import argparse
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('pages',type=int)
def parse_page_size(text):
    for suffix in ('KiB', 'kB'):
        if text.endswith(suffix):
            return int(text[:-len(suffix)]) * 1024
    return int(text)


p.add_argument('page_bytes', type=parse_page_size,
               help='Bytes or a Linux page size such as 4KiB or "4 kB"')
p.add_argument('--jsonl', action='store_true', help='Write one JSON object per result')
a = p.parse_args()
if a.pages<0 or a.page_bytes<1 or a.page_bytes & (a.page_bytes-1):
    p.error('Use nonnegative pages and a power of two page size')
total = a.pages*a.page_bytes
if a.jsonl:
    print(json.dumps({
        'pages': a.pages,
        'page_bytes': a.page_bytes,
        'total_bytes': total,
    }, allow_nan=False))
else:
    print(f'{total} bytes ({total/1048576:.3f} MiB)')
