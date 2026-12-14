"Kadane Algorithm"

arr=[-2,1,-3,4,-1,2,1,-5,4]

def maxKA(arr):
    currentSum = arr[0]
    maxSum = arr[0]

    for x in arr[1:]:
        currentSum = max(x, currentSum + x)
        maxSum = max(maxSum, currentSum)

    return maxSum

print(maxKA(arr))