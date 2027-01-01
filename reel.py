"""python reel.py beat.wav   •   macOS, Pillow, imageio-ffmpeg"""
from PIL import Image,ImageDraw,ImageFont
import math,sys,subprocess,functools
import imageio_ffmpeg
B='#111210'; W='#f5f4ed'; L='#d1ff38'; G='#343630'; C='#6342fa'
@functools.lru_cache(None)
def font(n,f):
 return ImageFont.truetype('/System/Library/Fonts/Supplemental/'+['Arial Bold','Arial Black','Arial','Arial Bold Italic'][f]+'.ttf',n)
def clamp(x): return min(1,max(0,x))
def ease(x): return 1-(1-clamp(x))**4
def frame(i):
 t=i/30
 bg=B if t<4 or t>=10 else L
 im=Image.new('RGB',(1080,1920),bg); d=ImageDraw.Draw(im)
 def txt(x,y,s,n,col=W,f=0,a='mm',limit=890):
  while font(n,f).getlength(s)>limit:n-=1
  d.text((x,y),s,font=font(n,f),anchor=a,fill=col)
 def box(x,y,w,h,r,c):d.rounded_rectangle((x,y,x+w,y+h),r,c)
 def line(points,c,w):d.line(points,c,w,joint='curve')
 def tick(x,y,r,c):line([(x-r,y),(x-r*.3,y+r*.65),(x+r,y-r*.65)],c,int(r*.23))
 ink=B if bg==L else W
 for k in range(7):
  x=80+k*132
  box(x,182,119,7,3,G if bg==B else '#accf39')
  if t>2*k:box(x,182,119*clamp(t/2-k),7,3,ink)
 txt(82,250,'БОТЫ  /  001',32,ink,1,'lm')
 txt(972,250,'ДЕМО',30,ink,0,'rm')
 if t<4:
  for j,s in enumerate(['6 СООБЩЕНИЙ','ДЛЯ ЗАПИСИ?']):
   txt(514,445+j*119+60*(1-ease((t+.1-j*.15)*4)),s,115,[W,L][j],1)
  for j,s in enumerate(['На завтра есть окно?','Да, на 15 или 18.','А после работы?','Есть ещё в 19:30.','Тогда в 19:30!','Как вас зовут?']):
   u=t-.32-j*.44
   if u<0:continue
   p=ease(u*5); w=font(48,0).getlength(s)+92
   x=88-560*(1-p) if j%2 else 943-w+560*(1-p)
   y=710+j*132+20*(1-p)
   box(x,y,w,110,49,G if j%2 else L)
   txt(x+46,y+55,s,48,W if j%2 else B,0,'lm')
  if t>3.03:
   v=ease((t-3.03)*5)
   sticker=Image.new('RGBA',(820,218)); sd=ImageDraw.Draw(sticker)
   sd.rounded_rectangle((0,0,819,217),108,C)
   sd.text((410,105),'А ЕСЛИ В 2 ТАПА?',font=font(76,0),anchor='mm',fill=W)
   sticker=sticker.rotate(8,Image.Resampling.BICUBIC,expand=True)
   im.paste(sticker,(70,int(905+1200*(1-v))),sticker)
 elif t<10:
  txt(518,442,'ЗАПИСЬ В БОТЕ' if t<6 else ('ВЫБИРАЮ ВРЕМЯ' if t<8 else 'ПОДТВЕРЖДАЮ'),98,B,1)
  y=580+int(1200*(1-ease((t-4)*3.5)))
  box(102,y+18,840,850,66,'#90af24');box(90,y,840,850,66,B)
  for j in range(3):
   line([(153+j*24,y+131),(181+j*24,y+64)],L,14)
  txt(265,y+101,'Срез  /  Барбершоп',48,W,0,'lm')
  line([(150,y+199),(869,y+199)],G,3)
  txt(152,y+281,'Стрижка',74,W,0,'lm')
  txt(152,y+361,'Завтра   •   45 минут',42,'#c6c7bd',2,'lm')
  for j,s in enumerate(['15:00','18:00','19:30']):
   selected=j==2 and t>=7
   x=150+j*245
   box(x,y+456,226,120,40,L if selected else G)
   txt(x+113,y+515,s,48,B if selected else W)
  box(150,y+660,717,124,62,C if 7<=t<9.5 else (L if t>=9.5 else G))
  txt(508,y+720,'Записаться' if t<9.5 else 'Готово!',50,B if t>=9.5 else W)
  for a,x,h in [(7,753,515),(9.5,508,720)]:
   u=t-a
   if -.72<u<.46:
    r=40+110*ease(max(0,u)*2.2);cy=y+h
    if u>0:d.ellipse((x-r,cy-r,x+r,cy+r),outline=W,width=max(1,int(10-21*u)))
    x+=int((1-ease((u+.72)*1.8))*330);cy+=int((1-ease((u+.72)*1.8))*560)
    pts=[(x+dx,cy+dy) for dx,dy in [(0,0),(19,119),(49,88),(80,140),(109,123),(79,72),(120,65),(0,0)]]
    d.polygon(pts,W);line(pts,B,6)
 elif t<12:
  y=550+int(1100*(1-ease((t-10)*4)))-int((t-10)*25)
  box(103,y,831,810,45,W)
  for j in range(21):
   x=126+j*39
   d.ellipse((x-13,y+796,x+13,y+824),B)
  box(438,y+60,160,160,80,L);tick(518,y+142,43,B)
  txt(518,y+312,'ВЫ ЗАПИСАНЫ',75,B,1)
  for j in range(24):box(135+j*32,y+405,16,3,1,B)
  txt(518,y+500,'Завтра в 19:30',82,B)
  txt(518,y+593,'Срез   /   Стрижка',42,B,2)
  for j in range(90):
   x=158+j*8;box(x,y+675,2+(j*j%5),69,0,B)
 else:
  for j,s in enumerate(['ДЕЛАЮ','БОТОВ ДЛЯ','БИЗНЕСА.']):
   u=ease((t-12-.105*j)*4)
   txt(80-960*(1-u),584+j*153,s,143,L if j==1 else W,1,'lm')
  if t>12.45:
   box(82,1110,849,153,76,L)
   txt(507,1184,'Напиши «БОТ» в директ',57,B)
  for j in range(3):
   x=101+j*93+int(22*math.sin(9*t))
   line([(x,1360),(x+40,1400),(x,1440)],L,16)
 return im
if __name__=='__main__':
 ff=imageio_ffmpeg.get_ffmpeg_exe()
 cmd=[ff,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-', '-i',sys.argv[1],'-af','afade=t=out:st=13.8:d=0.2','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','reel-01.mp4']
 with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
  for i in range(420):proc.stdin.write(frame(i).tobytes())
  proc.stdin.close()
  assert proc.wait()==0
