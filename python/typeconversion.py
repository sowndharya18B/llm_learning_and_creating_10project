num_int = 123 #integer type
num_float = 1.23 #float type
num_new = num_int + num_float #answer is returned in float because the left side is num_float
print("Value of num_new:",num_new)
print("datatype  of num_new:",type(num_new)) 

#num_int=124
#num_str="456"
#print(num_int+num_str)  #give typeeror:unsupported operand type(s) for +: 'int' and 'str'

num_int=134
num_str="456"
#explictly converted to int type
num_str=int(num_str)
print(num_int+num_str)