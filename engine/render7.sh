cd /home/claude/fable
(for s in s1 s3 s5 s7; do python3 render.py sc_ep07 $s > out/r_$s.log 2>&1; done) &
(for s in s2 s4 s6; do python3 render.py sc_ep07 $s > out/r_$s.log 2>&1; done) &
wait
