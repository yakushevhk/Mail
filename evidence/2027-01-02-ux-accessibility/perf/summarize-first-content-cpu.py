#!/usr/bin/env python3
import csv, statistics, sys
fields=['content_utime','content_stime','content_majflt','content_rss_kb','content_threads']
for path in sys.argv[1:]:
    rows=list(csv.DictReader(open(path)))
    print(path)
    for binary in ('baseline','current'):
        subset=[r for r in rows if r['binary']==binary]
        for field in fields:
            vals=[float(r[field]) for r in subset]
            print(f'  {binary} {field} median {statistics.median(vals)} mean {round(statistics.mean(vals),3)} min {min(vals)} max {max(vals)}')
