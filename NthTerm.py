import math
def isprime(num):
    a=2
    while a<=math.sqrt(num):
        if num%a<1:
            return False
        a=a+1
    return num>1
class Solution:
	def NthTerm(self, N):
		# Code here
		i = N
		j = i
        while 1:
            if isprime(i):
                return i - N
            elif isprime(j):
                return N - j
            i+=1
            j-=1
