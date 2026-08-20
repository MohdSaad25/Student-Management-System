import json
class Student:
    def __init__(self,Name,RollNo,Branch,Marks):
        self.Name = Name
        self.RollNo = RollNo
        self.Branch = Branch
        self.Marks = Marks
students=[]  
#################################################################

def add_student():
     name = get_valid_name()
     roll = get_valid_roll()
     branch = get_valid_branch()
     marks = get_valid_marks()
     student = Student(name,roll,branch,marks)
     students.append(student)

def get_valid_name():
          while True:
               name = input("Enter name:")
               if name.strip():
                    return name
               else:
                    print("Name cannot be empty")


def get_valid_roll():
          while True:
               try:
                    roll = int(input("Enter Roll No.: "))
                    duplicate = False
                    for s in students:
                         if s.RollNo == roll:
                              duplicate = True
                              break
                    if duplicate:
                              print("Roll No. already exists!")
                    else:
                         return roll
               except:
                    print("Enter a valid Roll No.")


def get_valid_branch():
               while True:
                    branch = input("Enter Branch name:")
                    if branch.strip():
                         return branch
                    else:
                         print("Branch Name cannot be empty")


def get_valid_marks():
               while True:
                    try:
                         marks = int(input("Enter Marks:"))
                         if 0<=marks<=100:
                              return marks
                         else:
                              print("Marks must be between 0 and 100")
                    except:
                         print("Enter Valid Number")     
        

     

#################################################################

def display():
     for s in students:
          print(f"______Details_of_{s.Name}______")
          print("Roll No.:",s.RollNo)
          print("Branch:",s.Branch)
          print("Marks:",s.Marks)

#################################################################

def search_student():
    to_search = int(input("Enter roll no. to search :"))

    for s in students:
          if s.RollNo == to_search:
               print(f"You are searching for {s.Name}")
               print("Branch :" ,s.Branch)
               print("Marks" ,s.Marks)
               return
    print("Student not found")

#################################################################

def update_student():
    to_update = int(input("Enter roll no. to update :"))

    for s in students:
          if s.RollNo == to_update:
               if input("Change name? (yes/no): ") == "yes":
                    s.Name = input("Enter new name: ")

               if input("Change branch? (yes/no): ") == "yes":
                    s.Branch = input("Enter new branch: ")

               if input("Change marks? (yes/no): ") == "yes":
                    s.Marks = int(input("Enter new marks: "))
               print("Updation Successful")
               return

    print("Student Not Found")   

#################################################################
def delete():
     to_delete = int(input("Enter Roll no. to delete details :"))

     for s in students:
          if s.RollNo == to_delete:
               students.remove(s)
               print("Student record deleted")
               return

     print("Student not found")   

#################################################################

print("\n====STUDENT MANAGEMENT SYSTEM====") 
def menu():
     print("1. ADD STUDENT")
     print("2. DISPALY DETAILS")
     print("3. SEARCH STUDENT")
     print("4. UPDATE DETAILS")
     print("5. DELETE DETAILS")
     print("6. SAVE DATA")
     print("7. EXIT")

     choice = input("Enter choice :")
     return choice

#################################################################

def st_to_dict(s):
     data = {
          'Name' : s.Name,
          'RollNO' : s.RollNo,
          'Branch' : s.Branch,
          'Marks' : s.Marks
     }

     return data
#################################################################
def save_data():
     Data=[]
     for st in students:
          Data.append(st_to_dict(st))
     with open("students.json" , "w") as files:
          json.dump(Data,files)

#################################################################
def load_student():
     try:
          with open("students.json" , "r") as file:
               data = json.load(file)

          for s in data:
               student = Student(s["Name"],
                              s["RollNO"],
                              s["Branch"],
                              s["Marks"])
               students.append(student)
     except:
          print("No Saved Data Found")
#################################################################

load_student()
while(True):
     choice=menu()
     if choice=='1':
          add_student()
     elif choice=='2':
          display()    
     elif choice=='3':
          search_student()
     elif choice=='4':
          update_student()
     elif choice=='5':
          delete()
     elif choice=='6':
          save_data()
     elif choice=='7':
          break
     else:
          print("Invalid Choice")

#################################################################


        