import re
string ="""Hello my number is 123456789 and myfriend'snumber is 987654321"""
regex='\d+'
match=re.findall(regex,string)
print(match)