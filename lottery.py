from random import sample

tupleni = (1,2,3,4,5,6,7,8,9,10,'a','b','c','d','e')

winner = sample(tupleni, 4)

word = ''.join(str(char) for char in winner)


# converted = []
# for x in winner:
#     converted.append(str(x))
# word = ''.join(converted)

print(f'if you match {word}, you are the winners')

