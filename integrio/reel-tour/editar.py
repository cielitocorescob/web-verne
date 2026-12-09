#!/usr/bin/env python3
# Reel "Recorrido por Integrio": fotos de los espacios con zoom lento, textos y cierre.
import subprocess, os
F='../campana-2027/fotos/'
# (foto, desplazamiento horizontal 0-1 dentro del recorte, duración)
SEG=[('fachada.png',.45,2.6),('aula.jpg',.5,2.2),('patio.jpg',.4,2.2),('arenero.jpg',.5,2.2),('psicomotricidad.jpg',.5,2.2),('pizarra.jpg',.55,2.2),('patio-aulas.jpg',.5,2.6)]
def run(a): subprocess.run(['ffmpeg','-nostdin','-v','error','-y']+a,check=True)
lista=[]
for i,(f,ox,d) in enumerate(SEG):
    n=int(d*30)
    base=(f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920:(iw-1080)*{ox}:(ih-1920)/2,"
          f"zoompan=z='1+0.08*on/{n}':d={n}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=720x1280:fps=30,setsar=1")
    fc=(f"[0:v]{base}[v];[1:v]format=rgba,fade=in:st=0.1:d=0.35:alpha=1,fade=out:st={d-0.4:.2f}:d=0.3:alpha=1[t];[v][t]overlay=0:0:shortest=1")
    run(['-loop','1','-i',F+f,'-loop','1','-i',f'out/txt/t{i}.png','-filter_complex',fc,'-t',f'{d}','-c:v','libx264','-pix_fmt','yuv420p','-r','30','-crf','18',f'out/seg/s{i}.mp4'])
    lista.append(f"file 's{i}.mp4'")
open('out/seg/lista.txt','w').write('\n'.join(lista)+'\n')
run(['-f','concat','-safe','0','-i','out/seg/lista.txt','-c','copy','out/seg/tomas.mp4'])
run(['-loop','1','-t','3','-i','out/cierre.png','-vf','fps=30,format=yuv420p','-c:v','libx264','-crf','18','out/seg/cierre.mp4'])
D=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','out/seg/tomas.mp4']))
run(['-i','out/seg/tomas.mp4','-i','out/seg/cierre.mp4','-filter_complex',f'[0][1]xfade=transition=fade:duration=0.4:offset={D-0.4:.3f},format=yuv420p','-c:v','libx264','-crf','18','-movflags','+faststart','out/integrio-reel-recorrido.mp4'])
print(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','out/integrio-reel-recorrido.mp4']).decode().strip())
