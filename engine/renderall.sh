cd /home/claude/fable
(for f in s4 s1 s6; do python3 render.py sc_ep05 $f; done) > out/logA.txt 2>&1 &
(for f in s3 s2 s5 s7; do python3 render.py sc_ep05 $f; done) > out/logB.txt 2>&1 &
wait
echo ALLDONE >> out/logA.txt
