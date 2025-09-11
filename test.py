import re
amer=['amer','amer1','amer2','amer3']

test="amer"
def get_name(string,amer):
    for name in amer:
        match= re.search(r'\b%s\b'%(name),string)
        if match:
            return name

print(get_name(test,amer))
