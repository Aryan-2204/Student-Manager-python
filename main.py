# Student Grade Management System
Student_grade={ }

#add student function
def add_student(name,grade):
    Student_grade[name]=grade
    print(f"Student{name}with grade{grade} added successfully.")
    
    
    
 #update student function   
def update_student(name,grade):
    if name in Student_grade:
        Student_grade[name]=grade
        print(f"Student{name}grade updated to{grade} successfully.") 
        
    else:
        print(f"Student{name}not found")


        
 #delete student function       
def delete_student(name):
    if name in Student_grade:
        del Student_grade[name]
        print(f"Student{name}deleted Successfully.:")
        
    else:
        print(f"Student{name}not found")
        
def view_students():
    if  Student_grade:
        for name,grade in Student_grade.items():
            print(f"Student:{name},Grade:{grade}")
    else:
        print("No students found.") 
        
        
        
        
def main():
    while True:
        print("\n Student Management System")
        print("1.Add Student")
        print("2.Update Student")
        print("3.Delete Student")
        print("4.View Students")
        print("5.Exit")
        
        choice = int(input("enter your choice (1-5):"))
        if choice ==1:
            name = input("Enter student name:")
            grade = input("Enter student grade:")
            add_student(name,grade)
        elif choice ==2:
            name= input("Enter student name:")
            grade = input("Enter new student grade:")     
            update_student(name,grade)
        elif choice ==3:
            name = input("Enter student name:")
            delete_student(name)
        elif choice ==4:
            view_students()
        elif choice ==5:
            print("Exiting the program. Goodbye!")
            break              
        else:
            print("Invalid choice. Please try again.")
            
            
            
if __name__ == "__main__":
    main()        