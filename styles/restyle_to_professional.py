"""Entry point: apply the DEFAULT Lead Book style (style_3_ksa).
Usage: python3 -I restyle_to_professional.py in.html out.html [YYYY-MM-DD] [--plain]
--plain gives style_2 (neutral professional, no KSA touches). Data is never changed."""
import sys,os,subprocess
here=os.path.dirname(os.path.abspath(__file__))
args=[a for a in sys.argv[1:] if a!='--plain']
script='restyle_style2.py' if '--plain' in sys.argv else 'restyle_ksa.py'
if script=='restyle_style2.py': args=args[:2]
subprocess.run([sys.executable,'-I',os.path.join(here,script)]+args,check=True)
