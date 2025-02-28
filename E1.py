
#for set fix length of the hash code
def enc1(Stri):

    A="ABCDEFGHIJKLMNOPQRSTUVXYZ"
    a="abcdefghijklmnopqrstuvxyz"
    ip="1234567890"
    r=len(Stri)
    d=(30-len(Stri))//3
    if r<30:
        for i in range(0,d):
            Stri+=A[i+(i*2)]
            Stri+=a[i+(i*2)]
            Stri+=ip[i]
            r+=1
        if len(Stri)==28:
            Stri+=a[7]
            Stri+=ip[3]
    else:
        d=len(Stri)
        Stri=Stri[(d-30):d]
    
    return Stri