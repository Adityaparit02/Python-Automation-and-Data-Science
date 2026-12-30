import sys
import os
import hashlib



#1024 : 1kb hence buffer is 1024 (Block in HDD and Page in RAM is of 1024 )

def CalculateChechsum(FileName):
    fobj = open(FileName,"rb")          #Read Binary
    hobj = hashlib.md5()                #1
    Buffer = fobj.read(1024)

    while (len(Buffer)>0):
        hobj.update(Buffer)             #4
        Buffer = fobj.read(1024)
    fobj.close()
    return hobj.hexdigest()             #3

def main():
    ret = CalculateChechsum("DemoX.txt")
    print("Checksum of file is : ",ret)

if __name__ =="__main__":
    main()