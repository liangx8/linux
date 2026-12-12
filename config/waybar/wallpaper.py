import io
import json
import pathlib
import random
import subprocess
import os
import os.path
import mylog
import counter
import waybarcfg



    
def listFiles(path):
    pn=pathlib.Path(path)
    if pn.exists():
        return [x.name for x in pn.iterdir() if x.name.endswith('.png') or x.name.endswith('.jpg')]
    else:
        return None
def newList(path,fn,logf):
    conts=listFiles(path)
    if conts==None:
        logf.info(f'读取目录{path}中到图片列表出错')
        return None
    logf.info("新列表")
    random.shuffle(conts)
    total=len(conts)
    headcont=["1"]+conts
    with fn.open('w') as lf:
        for x in headcont:
            lf.write(x)
            lf.write('\n')
    return os.path.join(path,conts[0])


def loadPic(path,name,logf):
    fn=pathlib.Path(os.path.join(path,name))
    if fn.exists():
        with fn.open() as lf:
            headcont=lf.readlines()
        size=len(headcont)
        if size>0:
            cur=int(headcont[0])
            total=size-1
            cur=cur+1
            if cur<total:
                headcont[0]=f'{cur}\n'
                with fn.open('w') as lf:
                    lf.writelines(headcont)
                wpname=headcont[cur]
                if wpname.endswith('\n'):
                    return os.path.join(path,wpname[:-1])
                else:
                    return os.path.join(path,wpname)
    return newList(path,fn,logf)
class WallpaperAwww():
    '''{"wallpaper":{"path":"wallpaper path","count_total":10}},"log":{"file":"log file name"}}'''
    def __init__(self,wpcfg,logname):
        self.__dir=wpcfg['path']
        self.__log=mylog.WaybarLog(logname)
        self.__counter=counter.Counter('/tmp/wallpaper.count',wpcfg.get('count_total',100))
        self.__cntnum=wpcfg.get('count_total',100)
        self.__piclist=wpcfg.get('pic-list','pic-list.txt')
    def action(self):
        val=self.__counter.valueBeforeDec()
        if val==0:
            wp=loadPic(self.__dir,self.__piclist,self.__log)
            self.__log.info(f'运行awww 设置背景 {wp}')
            result = subprocess.run(['awww', 'img', '-t', 'random' ,wp], capture_output=True, text=True, check=True)
        self.__text=f'{val}'
    def atOnce(self):
        wp=loadPic(self.__dir,self.__piclist,self.__log)
        self.__log.info(f'手动设置背景 {wp}')
        try:
            res=subprocess.run(['awww', 'img','--resize','fit', '-t', 'random' ,wp], capture_output=True, text=True, check=True)
        except subprocess.CalledProcessError as e:
            self.__log.info(e)

    def dump(self):
        print(json.dumps({
            "text": self.__text,
            "class": "custom/wallpaper"
        }))

if __name__=='__main__':
    import sys
    try:
        cfg=waybarcfg.loadcfg(os.environ['HOME']+'/.config/waybar/waybar.ini')
    except Exception as e:
        raise(e)
        
    
    wa=WallpaperAwww(cfg['wallpaper'],cfg['log']['file'])
    if len(sys.argv)>1:
        if sys.argv[1]=='next':
            wa.atOnce()
            exit()
        if sys.argv[1]=='test':
            exit()
            
    wa.action()
    wa.dump()
    

