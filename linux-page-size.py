#!/usr/bin/env python3
"""Convert memory page counts to bytes and MiB for Linux diagnostics"""
import argparse
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('pages',type=int)
p.add_argument('page_bytes',type=int)
a = p.parse_args()
if a.pages<0 or a.page_bytes<1 or a.page_bytes & (a.page_bytes-1):
    p.error('Use nonnegative pages and a power of two page size')
total = a.pages*a.page_bytes
print(f'{total} bytes ({total/1048576:.3f} MiB)')
