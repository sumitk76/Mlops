class employee:
    # special method/magic method/dunder method - constructor
    def __init__(self):
        self.empid ="123"
        self.name = "sumit"
        self.salary = "50000"
        self.designation = "SDE"
        self.travel()
        print(id(self))

    def travel(self):
        print("traveeling to the world")
sam = employee()
print(id(sam))

