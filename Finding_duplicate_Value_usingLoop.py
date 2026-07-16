#Find Duplicate Value using loop

List = [ 'H' , 'A' , 'R' , 'S' , 'H' , 'A' , 'L' , '+' , 'K' , 'H' , 'A' , 'I' , 'R' , 'N' , 'A' , 'R']
Duplicates = []
for value in List:
    if List.count(value)>1:
        if value not in Duplicates:
            Duplicates.append(value)
print(Duplicates)
