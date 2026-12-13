import re, glob
n, = glob.glob('/input/*')
out = open(n.replace('in', 'out'), 'w')
for rows in re.split('.+ .+', open(n).read())[1:]:
    dist = [-1] * len(rows)
    dist[rows.find('S')] = 0; queue = [rows.find('S')]
    for start in queue:
        for nxt in start + 1, start + rows.find('\n', 1), start - rows.find('\n', 1), start -1:
            if nxt in range(len(rows)) and rows[nxt]>'#'and dist[nxt] == -1: dist[nxt] = dist[start] + 1; queue.append(nxt)
    print(dist[rows.find('E')], file=out)