


#trying two ways to make a list



#challenge 1- using a nested loop
scores = [2, 8, 1, 4, 3, 5, 9, 0, 6, 7]
print(scores)
size = len(scores)

for count in range(0, size - 1):
    for count2 in range(0, size - 1):
            if scores[count2] > scores[count2 + 1]:
                temp = scores[count2]
                scores[count2] = scores[count2 + 1]
                scores[count2 + 1] = temp

print(scores)


#challenge 2
#In this new bubble sort algorithm, the outer for … loop has been replaced by a condition-controlled while … loop.

scores = [2,8,1,4,3,5,9,0,6,7]
size = len(scores)
no_swaps = None
while not(no_swaps):
  no_swaps = True
  for count2 in range(0, size - 1):
    if scores[count2] > scores[count2 + 1]:
      no_swaps = False
      temp = scores[count2]
      scores[count2] = scores[count2 + 1]
      scores[count2 + 1 ] = temp
  print(scores)
