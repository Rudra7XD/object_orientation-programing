class Employee :
    def __init__(self) :
        print("Employee created")
    def __del__(self) :
        print("destructor called")    

def create_object( ) :
    print("Creating object.........")
    obj = Employee()
    print("Function ended..........")
    return obj

print('calling create_object() function....')
object = create_object()
print("End of program")