
key = (int(input()))
msg = input()
message = []

def scramble(key,val):
    code = val[-key:]
    out = code+val[:len(val)-key]        
    return out

while msg != '':
    scram = scramble(key,msg)
    message.append(scram)
    msg = input()
for m in message:
    print(m)
