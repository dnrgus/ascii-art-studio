"""Regression check: rendered RGB channels and aspect ratio survive scaling."""
import os
os.environ['SDL_VIDEODRIVER']='dummy'
os.environ['PYGAME_HIDE_SUPPORT_PROMPT']='1'
import pygame
import numpy as np
from asciiart.player import PygameDisplay

display=PygameDisplay('RGB regression',864,1540)
img=np.zeros((1540,864,3),np.uint8)
img[:,:288]=(255,0,0); img[:,288:576]=(0,255,0); img[:,576:]=(0,0,255)
for w,h in [(512,912),(640,500),(500,800),(864,1540)]:
    pygame.display.set_mode((w,h),pygame.RESIZABLE,depth=32)
    display.show(img)
    screen=pygame.display.get_surface()
    scale=min(w/864,h/1540)
    tw,th=round(864*scale),round(1540*scale)
    x,y=(w-tw)//2,(h-th)//2
    for j in range(3):
        rgb=screen.get_at((x+int(tw*(j+.5)/3),y+th//2))[:3]
        assert rgb[j]>=245 and all(rgb[k]<=5 for k in range(3) if k!=j), (w,h,j,rgb)
    for j in [x+1,x+tw-2]:
        assert max(screen.get_at((j,y+th//2))[:3])>=245, (w,h,j,'missing pixels')
    if x>0: assert screen.get_at((0,h//2))[:3]==(0,0,0)
    print('PASS',w,h,'RGB and aspect-preserving scale')
pygame.quit()
