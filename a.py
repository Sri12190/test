f = open( 'Screenshot_20230102_202644.png', "rb")

f1 = open('data.png','wb')

for i in f:
    f1.write(i)