import os, sys, datetime

ROMAN_MAP = [(1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]

def toRoman(num, formatHtml=False, logFile="conversions.log", cache={}):
    if num in cache:
        return cache[num]
    res = ""
    n = num
    for val, sym in ROMAN_MAP:
        while n >= val:
            res+=sym
            n-=val
    if formatHtml == True:
        res = "<span class='roman'>" + res + "</span>"
    try:
        f = open(logFile, "a")
        f.write(str(datetime.datetime.now()) + " - converted " + str(num) + " to " + res + "\n")
        f.close()
    except:
        pass
    cache[num] = res
    return res

def from_roman(s):
    if s == None or len(s) == 0:
        return 0
    vals = {'I':1, 'V':5, 'X':10, 'L':50, 'C':100, 'D':500, 'M':1000}
    s = s.upper()
    total=0
    i=0
    while i < len(s):
        if i+1 < len(s) and vals[s[i]] < vals[s[i+1]]:
            total += vals[s[i+1]] - vals[s[i]]
            i+=2
        else:
            total += vals[s[i]]
            i+=1
    print("Parsed roman numeral:", s, "->", total)
    return total
