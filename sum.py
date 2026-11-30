psum=nsum=0
number=int(input("enter a number"))
while(number!=-1):
    if(number>0):
        psum=psum+number
    #elif(number<0):
    #   
    else:
        nsum=nsum+number
        #zerocount==zerocount
        
    number=int(input("enter a number"))
print(f"sum of all postive numbers{psum}")
print(f"sum of all negative numbers{nsum}")