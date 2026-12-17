# Q1. Array Problem – Find the Longest Subarray with a Given Sum (20 Marks)
# You are given an array of positive integers and a target sum K.

# Write a Python program to find the length of the longest contiguous subarray whose sum is equal to the given target sum.

# Input:
# arr = [1, 2, 3, 1, 1, 1, 1, 2, 3]k = 5

arr=[1, 2, 3, 1, 1, 1, 1, 2, 3]
k=5

left=0
right=0
total=0
max_length =0

while right<len(arr):
    total+=arr[right]
    while total>k:
        total-=arr[left]
        left+=1
    if total ==k:
        length=right-left+1
        # max_length=max(max_length,length)
        if max_length<length:
            max_length=length
    right += 1
print("length og longest subarray", max_length)

