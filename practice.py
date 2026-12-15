    #Using different logic
    #converting decimal to binary digits
    print('Converting decimal to binary digits')
    number=int(input())
    rev_binary=""
    if number!=0:
        while(number>0):
            rem=number%2
            rev_binary+=str(rem)
            number=number//2
        binary="".join(reversed(rev_binary))
    else:
        binary="0000"
    print(binary)
    #printing the LCM of two numbers
    print('Printing the Least Common Multiple of two numbers')
    a=int(input())
    b=int(input())
    lcm=1
    temp1=a
    temp2=b
    if a==0 or b==0:
        print("LCM is 0")
    else:
        while (temp1!=1 or temp2!=1):
            for i in range(2,max(temp1,temp2)+1):
                if temp1%i==0 or temp2%i==0:
                    lcm*=i
                    temp1=int(temp1/i) if temp1%i==0 else temp1
                    temp2=int(temp2/i) if temp2%i==0 else temp2
                    break
            print(temp1,temp2)
        print(f"The LCM of {a} and {b} is {lcm}")
    #printing the GCD of two numbers
    print('Printing the Greatest Common Divisor of two numbers')
    a=int(input())
    b=int(input())
    gcd=1
    if a==0 or b==0:
        gcd=0
    elif b%a==0 or a%b==0:
        if b%a==0:
            gcd=a
        else:
            gcd=b
    else:
        for i in range(1,min(a,b)):
            if a%i==0 and b%i==0:
                gcd=i
    print(f"The GCD of {a} and {b} is {gcd}")
#Optimized logic for LCM,GCD,Decimal to binary
#GCD
def gcd():
    a=int(input())
    b=int(input())
    i=min(a,b)
    gcd=1
    while i>=1:
        if a%i==0 and b%i==0:
            gcd=i
            break
    print(f"GCD of {a} and {b} is {gcd}")
    return gcd
    #LCM
def lcm():
    a=int(input())
    b=int(input())
    i=max(a,b)
    lcm=1
    while i<=a*b:
        if i%a==0 and i%b==0:
            lcm=i
            break
    print(f"LCM of {a} and {b} is {lcm}")
    return lcm
    #decimal to binary conversion
def dec_to_bin():
    num=int(input())
    binary=""
    while(num>0):
        rem=num%2
        binary=str(rem)+binary
        num=num//2
    print(binary)
    return binary
    #Binary to Decimal Conversion
def bin_to_dec():
    num=input()
    dec=0
    for i in range(len(num)):
        if num[i]=="1":
            dec+=math.pow(2,len(num)-i-1)
    print(dec)
    return dec
#Finding Max,second max
#Remove Duplicates
#K rotations
#Pascal Triangle
#hollow diamond
def max(nums):
    nums.sort()
    return nums[-1]
def second_max(nums):
    nums.sort()
    return nums[-2]
# print(max([2,3,1,0,9,8]))
# print(second_max([2,3,1,0,9,8]))
# printing the largest substring with out dups
def has_no_duplicate(s):
    i=0
    n=len(s)
    while (i<n):
        if s.count(s[i])!=1:
            return 0
        i+=1
    return 1

def largest_sub_string(s):
    i=0
    n=len(s)
    largest_sub_string=""
    while(i<n):
        sub=""
        j=i
        while(j<n):
            sub+=s[j]
            j+=1
            print(sub)
            if has_no_duplicate(sub):
                largest_sub_string=sub if len(largest_sub_string)<len(sub) else largest_sub_string
        i+=1
    return largest_sub_string
s=input()
print(f"Largest sub string in {s} is {largest_sub_string(s)}")

def is_palindrome(s):
    n=len(s)
    i=0
    j=n-1
    while(i<j):
        if s[i]!=s[j]:
            return 0
        i+=1
        j-=1
    return 1
def largest_palindrome(s):
    i=0
    n=len(s)
    palindrome=""
    while(i<n):
        sub=""
        j=i
        while(j<n):
            sub+=s[j]
            j+=1
            print(sub)
            if is_palindrome(sub):
                palindrome=sub if len(palindrome)<len(sub) else palindrome
        i+=1
    return palindrome
print(f'Largest palindrome in {s} is {largest_palindrome(s)}')