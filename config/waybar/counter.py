import pathlib
class Counter:
    def __init__(self,name,top):
        self.__fname=name
        self.__top=top
    def valueBeforeDec(self):
        fn=pathlib.Path(self.__fname)
        if fn.exists():
            with open(self.__fname) as cntf:
                line=cntf.readline()
                try:
                    cnt=int(line)
                except:
                    cnt=self.__top
        else:
            cnt=self.__top
        if cnt==0:
            self.setValue(self.__top)
        else:
            self.setValue(cnt-1)
        return cnt
    def setValue(self,val):
        with open(self.__fname,'w') as cntf:
            cntf.write(f'{val}')

