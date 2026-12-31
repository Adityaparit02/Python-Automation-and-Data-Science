import sys
import os
import hashlib

def CalculateChechsum(FileName):
    fobj = open(FileName,"rb")          #Read Binary
    hobj = hashlib.md5()                #1
    Buffer = fobj.read(1000)

    while (len(Buffer)>0):
        hobj.update(Buffer)             #4
        Buffer = fobj.read(1000)
    fobj.close()
    return hobj.hexdigest()             #3

def main():
    ret = CalculateChechsum("DemoX.txt")
    print("Checksum of file is : ",ret)

if __name__ =="__main__":
    main()