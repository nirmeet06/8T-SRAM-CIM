# make_din.py  — edit W, run: python make_din.py
W = [  # rows 1..8 for each column 1..8  (+1 or -1)
 [+1,+1,+1,-1, -1,-1,+1,+1],   # col 1
 [+1,+1,-1,-1, -1,-1,+1,+1],   # col 2
 [+1,-1,-1,-1, -1,-1,+1,+1],   # col 3
 [-1,-1,-1,-1, -1,-1,+1,+1],   # col 4
 [-1,+1,+1,-1, -1,-1,+1,+1],   # col 5
 [-1,-1,+1,-1, -1,-1,+1,+1],   # col 6
 [+1,-1,+1,-1, -1,-1,+1,+1],   # col 7
 [-1,+1,-1,-1, -1,-1,+1,+1],   # col 8
]
v = lambda w: 0 if w == 1 else 1.2          # +1 -> 0 V, -1 -> 1.2 V
cur = v(W[0][0]); pts = [(0, cur)]
for c in range(8):
    for r in range(8):
        t = 16*c + 2*r + 0.3                 # DIN changes 0.3 ns after each row change
        new = v(W[c][r])
        if new != cur:
            pts += [(t, cur), (t + 0.01, new)]; cur = new
with open("din.txt", "w") as f:
    for t, val in pts:
        f.write(f"{t}n {val}\n")
print("din.txt written")