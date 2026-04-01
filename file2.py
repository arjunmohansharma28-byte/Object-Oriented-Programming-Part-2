class Employee:
    def __init__(self):
        print('Employee created')
    def __del__(self):
        print("Destructer Called")
def Create_obj():
    print('Making Object..........')
    obj = Employee()
    print('function end...........')
    return obj
print('Caliing Create_obj() function............')
obj = Create_obj()
print('Program End..........')