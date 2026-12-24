# 1 Implement Binary search and print the number of comparisons done to find the element.
# Assume you start the comparison from the middle element. (10 Marks)

def bin_srch(arr, target):
    right = len(arr)-1
    left = 0
    comparisons = 0
    position = -1
    if len(arr)==0:
        print("Invalid")
    else:

        while left <= right:
            mid = (left+right)//2
            comparisons += 1
    
            if arr[mid] == target:
                position = mid
                break
            elif target < arr[mid]:
                right = mid-1
            else:
                left = mid+1

        print("Comparisons:", comparisons)
        print("Position:", position)

arr = [23,24,25,26,78,89,99]
target = 1

bin_srch(arr,target)

# 2)Given an array of years, print all the years that are leap years. (5M) 
# A year is a leap year if it meets either of these conditions 
# Divisible by 400: Any year that can be divided evenly by 400 is a leap year (for example, 1600 and 2000)Divisible by 4 and not by 100: Any year that is divisible by 4, as long as it is not divisible by 100, is a leap year (for example, 2004 or 2024). [1, 2, 3]
# Quick Examples
# 2000: Leap year (divisible by 400)
# 2004: Leap year (divisible by 4, not by 100)
# 1900: Not a leap year (divisible by 100, but not by 400)
# 2023: Not a leap year (not divisible by 4)

def leap_yr(years):
    for i in range(0,len(years)):
        if years[i] % 400 ==0:
            print("Leap year")
        elif years[i] % 4 == 0 and years[i] %100 !=0:
            print("Leap year")
        elif years[i] % 100 ==0 and years[i] % 400!=0:
            print("not a leap year")
        elif years[i] % 4 !=0:
            print("not a leap year")          
            
years=[ 2000, 2004, 2006, 2012, 2016, 2020, 2024, 2028, 2032, 2036, 2040, 2044, 2002, 2052, 2010, 2060]  
leap_yr(years)


# Given an array of strings, find the string that comes
# first alphabetically without using any library functions.

def alp_ordr(words):
    result=words[0]
    for i in range(0,len(words)):
        if words[i]< result:
            result=words[i]
    print(result)
words=["Banana", "Apple", "Apricot", "bat", "ball"]
alp_ordr(words)