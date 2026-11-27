line1 = input('')
line2 = input('')
line3 = input('')

if line1 != line3:
    if line2 != line3:
        print (line3)
    else:
        if line1 == line3:
            print (line2)
else:
    print (line1)
    
