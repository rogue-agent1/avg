#!/usr/bin/env python3
"""avg - Running average calculator. Zero deps."""
import sys,math
def main():
    nums=[];
    if len(sys.argv)>1:nums=[float(x) for x in sys.argv[1:]]
    else:nums=[float(l.strip()) for l in sys.stdin if l.strip()]
    if not nums:print('No data');sys.exit(1)
    print(f'Count:  {len(nums)}')
    print(f'Sum:    {sum(nums):.4f}')
    print(f'Mean:   {sum(nums)/len(nums):.4f}')
    print(f'Median: {sorted(nums)[len(nums)//2]:.4f}')
    if len(nums)>1:
        mean=sum(nums)/len(nums)
        std=math.sqrt(sum((x-mean)**2 for x in nums)/(len(nums)-1))
        print(f'StdDev: {std:.4f}')
if __name__=='__main__':main()
