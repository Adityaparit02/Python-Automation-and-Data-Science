class Demo:                                 #menue(defination)
    def __init__(self):                     #constructor
        print("Inside Constructor")

    def __del__(self):                      #destructor (gets called only after end of program)
        print("inside destructor")


obj1=Demo()
obj2=Demo()

print("End of application")