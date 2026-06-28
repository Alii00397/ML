#Data Structure & Algorithm's (Python):

#TOPICS:.
# Time Complexity & Runtime Analysis (5)
# Searching and Sorting (14)
# Recusrions (10)
# Dynamic Programming (12)
# Trees (12)
# Graphs (10)


# Input kya hai? (Size? Type? Range?)
# Kya output chahiye?
# Kya relation hai input aur output me?

#01: Time Complexity & Runtime Analysis:
#Time complexity , Based on input size(n),to measure the time of output's algorithm.
#Time compexity occure (start) when repetition code write in program(loops,recursions)
#Worst case: Big O:
                  #1: Big(1)
                  #2: Big(n)
                  #3: Big(n`2)
                  #4: Big(log n)
                  #5: Big(n log n)

# a = 5
# while(a<=50):
#     print(a)
#     a+=5

# for a in range(5,51,5):
#     print(a)


# import time
# start = time.time()              #time

# arr = [7,4,3,2]
# print(sorted(arr))

# end = time.time()
# print(f'Time: {end-start:.10f}')   #time



#Searching:.


# i = 9
# y = 9
# if i==y:
    
# target = 6
# def linear(list,target):
     
#     for i in range(len(list)):
#         if list[i]==target:
#             print(f'element fount at index: {i}')
#             return
#     print('element not found')
# linear(list,target)


#PPPPPPPEEEENNNNNNNDDDDDDIIIIINNNNNGGGGGGGGG...




# Playfair (Simple)
import string

def playfair(key,text,mode):
    key=key.upper().replace("J","I")
    text=text.upper().replace("J","I").replace(" ","")

    s=""
    for i in key+string.ascii_uppercase:
        if i not in s and i!="J":
            s+=i

    mat=[s[i:i+5] for i in range(0,25,5)]

    def pos(c):
        for i in range(5):
            for j in range(5):
                if mat[i][j]==c:
                    return i,j

    if mode=="E":
        if len(text)%2: text+="X"

    res=""

    for i in range(0,len(text),2):
        r1,c1=pos(text[i])
        r2,c2=pos(text[i+1])

        if r1==r2:
            k=1 if mode=="E" else -1
            res+=mat[r1][(c1+k)%5]+mat[r2][(c2+k)%5]

        elif c1==c2:
            k=1 if mode=="E" else -1
            res+=mat[(r1+k)%5][c1]+mat[(r2+k)%5][c2]

        else:
            res+=mat[r1][c2]+mat[r2][c1]

    return res


k=input("Key: ")
t=input("Text: ")

c=playfair(k,t,"E")
print("Enc:",c)
print("Dec:",playfair(k,c,"D"))
