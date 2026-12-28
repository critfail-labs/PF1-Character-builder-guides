"""Phrase books: many blocks of like texts, each unpacked by itself, that still share what they have in common.

Rules texts say the same things over and over. One long packed text would use that, but then the page had to unpack all of it to
read one feat. With a book the text model reads the book once and starts every block of its kind from there (pack_lib.py).

  make(blocks, size)   the phrases that come back in most of the blocks, about `size` bytes.
"""
import collections, heapq, re

WORDS = re.compile(rb'[A-Za-z0-9\x80-\xff]+[^A-Za-z0-9\x80-\xff]*|[^A-Za-z0-9\x80-\xff]+')
RUN, PIECE = 4, 24  # words in a row that count as the same phrase; words in one piece of the book

def make(blocks, size):
    """Takes the piece whose phrases stand in the most other blocks, then the next best without what is already in, until the book is
    full. The best go last: the nearer a phrase is, the fewer bits it takes to point at it."""
    texts = [WORDS.findall(b) for b in blocks]; found = collections.Counter()
    for t in texts: found.update(set(zip(*(t[i:] for i in range(RUN)))))
    taken, heap, out, full = set(), [], [], 0
    def runs(t, i): return [(j, tuple(t[j:j + RUN])) for j in range(i, min(i + PIECE, len(t) - RUN + 1))]
    def worth(t, i):
        new = {r: len(t[j]) for j, r in runs(t, i) if r not in taken}
        return sum(min(found[r] - 1, 50) * n for r, n in new.items()) / max(1, sum(map(len, t[i:i + PIECE])))
    LEAST = 0.3
    for a, t in enumerate(texts):
        for i in range(0, len(t), PIECE):
            w = worth(t, i)
            if w > LEAST: heap.append((-w, a, i))
    heapq.heapify(heap)
    while heap and full < size:
        _, a, i = heapq.heappop(heap); t = texts[a]; w = worth(t, i)
        if heap and w < -heap[0][0]:  # other pieces took some of its phrases: back in the line
            if w > LEAST: heapq.heappush(heap, (-w, a, i))
            continue
        piece = b''.join(t[i:i + PIECE]); out.append(piece); full += len(piece); taken.update(r for _, r in runs(t, i))
    return b''.join(reversed(out))
