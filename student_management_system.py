class Student:
    def __init__(self,name,rollno,age,branch,cgpa):
        self.name=name
        self.rollno=rollno
        self.age=age
        self.branch=branch
        self.cgpa=cgpa

    def display(self):
        print(f"Name:{self.name}")
        print(f"Roll no:{self.rollno}")
        print(f"Age:{self.age}")
        print(f"Branch:{self.branch}")
        print(f"Cgpa:{self.cgpa}")

    def is_adult(self):
        if self.age>=18:
            print(f"{self.name} is a adult")
        else:
            print(f"{self.name} is a minor")       

    def grade(self):
        if self.age==18:
            print(f"{self.name} is currently pursuing first year")
        elif self.age==19:
            print(f"{self.name} is currently pursuing second year")
        else:
            print("other")        

    def change_age(self,new_age):
        self.age=new_age

    def change_branch(self,new_branch):
        self.branch=new_branch

    def change_cgpa(self,new_cgpa):
        self.cgpa=new_cgpa



student1=Student("sia",6,18,"cmpn",8.75)
student2=Student("ria",12,18,"CA",8.1)
student3=Student("krishna",10,19,"NEET",9)
student4=Student("ravi",7,18,"cmpn",7.5)


student1.change_age(19)
student3.change_age(20)
student2.change_cgpa(8.9)
student3.change_branch("dr")

students=[student1,student2,student3,student4]

print("===== Student Management System =====")

print("1. Display All Students")
print("2. Search by Roll Number")
print("3. Search by Branch")
print("4. Find Topper")
print("5. Add Student")
print("6. Delete Student")
print("7. Update Student")
print("8. Exit")
while True:    
    select=int(input("enter choice:"))
    match select:
        case 1:
            for student in students:
                student.display()
                print()

        case 2:
            x=int(input("enter the rollno to be found:"))

            found=False

            for student in students:
                if student.rollno==x:
                    student.display()
                    print()
                    found=True
                    break

            if not found:
                print("student not found, try again!")   

            print()    

        case 3:
            branch=input("enter a branch to be search:").lower()
            branch_found=False
            for student in students:
                if student.branch.lower()==branch:
                    student.display()
                    branch_found=True
                    print()   
            if not branch_found:
                print("No students found in this branch.")         
            print()


        case 4:
            topper=students[0]
            for student in students:
                if student.cgpa>topper.cgpa:
                    topper=student
            print("---Our topper---")
            topper.display()   
            print("----------------")     
            # print(f"{topper.display()} is a topper") 

        case 5:
            while True:
                name=input("enter a name:")
                rollno=int(input("enter a rollno:"))
                duplicate_rollno=False
                for student in students:
                    if rollno==student.rollno:
                        duplicate_rollno=True
                        print("student with that roll no already exist")
                        break
                if duplicate_rollno:
                    continue    
                age=int(input("enter a age:"))
                branch=input("enter the branch:")
                cgpa=float(input("enter a cgpa:"))
                
                new_student=Student(name,rollno,age,branch,cgpa)
                students.append(new_student)

                add=input("do you want to continue to add student(y/n):").lower()
                if add=="n":
                    break   

        case 6:
            delete=int(input("enter the rollno to delete:"))
            delete_rollno=False
            for student in students:
                if delete==student.rollno:
                    delete_rollno=True
                    students.remove(student)
                    print("Student deleted")
                    break
            if not delete_rollno:
                print("Student not found")  

            print("\n---Remaining Students---") 
            for student in students:
                student.display()
                print()
            print("--------------------------")

        case 7:
            roll_no=int(input("enter rollno to update:"))
            update=False
            for student in students:
                if roll_no==student.rollno:
                    update=True
                    print("\n1. Change Age")
                    print("2. Change Branch")
                    print("3. Change CGPA")
                    print("4. Quit")
                    choice=int(input("enter choice to update:"))
                    match choice:
                        case 1:
                            age=int(input("enter age to update:"))
                            student.change_age(age)
                            student.display()
                        case 2:
                            branch=input("enter branch to update:")
                            student.change_branch(branch)
                            student.display()
                        case 3:
                            cgpa=float(input("enter cgpa to update:"))
                            student.change_cgpa(cgpa)
                            student.display()
                        case 4:
                            print("QUIT")
                        case _:
                            print("invalid choice")
                    break       
            if not update:
                print("student not found") 

        case 8:
            print("Exit")
            break

        case _:
            print("invalid choice")

# students=[student1,student2,student3]
# for student in students:
#     student.display()
#     student.is_adult()
#     student.grade()
#     print()