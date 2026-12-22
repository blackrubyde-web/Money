n=$1; python relief.py $n | tail -1; python chk.py relief_$n.brep | tail -4; python parts.py platte_$n | tail -1; python chk.py p_platte_$n.brep | tail -2; python export.py platte_$n
