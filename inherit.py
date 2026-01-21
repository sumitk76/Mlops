class ParentClass:
    # Class attribute
    ATTRIBUTE = "Parent Attribute Value"

class ChildClass(ParentClass):
    # Override the class attribute
    ATTRIBUTE = "Child Attribute Value"

print(f"Parent class attribute: {ParentClass.ATTRIBUTE}")
print(f"Child class attribute: {ChildClass.ATTRIBUTE}")

# Accessing through an instance also uses the child's attribute
child_instance_2 = ChildClass()
print(f"Child instance attribute: {child_instance_2.ATTRIBUTE}")
