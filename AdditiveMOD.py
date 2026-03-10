import time

start_timer = time.perf_counter()

def addMOD():
    i = 2 #this is the number you're using as the mod so like if you are doing mod3 of 34 then this is 3
    n = 0 #this is the recursive additive variable it gets added recursivley 
    k = 3643 #this is the number you're taking the mod of
    count = 0 #this is a counter it begins at 0

    while n < k:
        n = n + i
        count = count + 1
        
    if n == k:
        print({count})
    elif n > k:
        print({count-1})
        print({abs(n-k-i)})
addMOD()

end_timer = time.perf_counter()
print(f"time taken {elapsed_time:.4f} s")