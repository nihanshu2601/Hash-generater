#changes in the words of fix length of hash code
import E2
def enc2(Stri):
    temp=""
    for i in Stri:
        if i.isspace():
            temp+="K"
        else:
            i=chr(ord(i)+2)
            temp+=i
    A="ABCDEFGHIJKLMNOPQRSTUVXYZ"
    a="abcdefghijklmnopqrstuvxyz"
    temp1=""
    count=0
    for i in range(0,len(temp)):
        if i%2==0 and i<23:
            temp1=temp1+A[i+2]+temp[i]+a[i]
        elif i%7==0 and i<23:
            temp1=temp1+A[i+3]+temp[i]+a[i+1]
        else:
            temp1+=temp[i]

    temp1=temp1[(len(temp1)-30):len(temp1)]
    return temp1