#arges (value lenghth argument)
#def fun( *tan):
 #   print(tan,type(tan))

#fun(8,"taniya")
#fun(8,22)
def student_details(*mark,name,id,year):
    print(f,"id-{id} name:{name} yera:{year}")
    print(mark)
student_details(8,22,id=8,name="taniya",year=2008)
