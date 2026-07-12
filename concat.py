a="harshal"
b="\tkhairnar"
print(a+b)#concat

print(len(a+b)) #len of str

str=a+b
print(str[5]) #index of str
print(str[0:5])#slicing


#string function
print(str.endswith("nar")) #last end seq ==>print True 
print(str.capitalize()) #cap 1st letter 
print(str.replace("H","h")) #Replace old val to new val
print(str.find("s"))#retrun indx of 1st occurance
print(str.count("h"))#all occurance