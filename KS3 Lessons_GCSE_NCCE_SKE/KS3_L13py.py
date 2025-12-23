#This activity demonstrates nested loops through the bubble sort algorithm, where numbers
#in a list are repeatedly compared and swapped until the list is sorted

scores = [2,8,1,4,3,5,9,0,6,7]
print(scores)
size = len(scores)
for count in range(0, size - 1):
  for count2 in range(0, size - 1):
    if scores[count2] > scores[count2 + 1]:
      temp = scores[count2]
      scores[count2] = scores[count2 + 1]
      scores[count2 + 1 ] = temp
  print(scores)
