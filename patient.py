patients=[]
while True:
    print("""
          1.Add patient
          2.view patient
          3.update patient
          4.delete patient
          5.exit
          """)
    choice=int(input("enter your choice:"))
    if choice==1:
        number=int(input("enter the number of patient you want to add:"))
        for i in range(1,number+1):
            print("patient",i)
            pid=int(input("enter the patient id:"))
            pname=input("enter the patient name: ")
            age=int(input("enter the age of patient:"))
            gender=input("enter the gender of patient:")
            disease=input("enter the diseases of patient:")
            phone=input("enter the phone number of patients:")
            patients.append([pid,pname,age,gender,disease,phone])
            
        print("Patient details addedd successfully")
    elif choice==2:
        for i in patients:
            print(i)
    elif choice==3:
        up_pid=int(input("enter the id you want to update:"))
        for i in patients:
            if i[0]==up_pid: 
                i[1]=input("Enter the name of the patient:")
                i[2]=int(input("Enter the age of the patient:"))
                i[3]=input("Enter the gender of the patient:")
                i[4]=input("Enter the disease of the patient:")
                i[5]=int(input("enter the phone number of the patient:"))
                print("patient details updated successfully")
                
            else:
                print("patient not found")
    elif choice==4:
        did=int(input("enter the patient id you want to delete:"))
        for i in patients:
            if i[0]==did:
                patients.remove(i)
                print("patient details deleted successfully")
            else:
                print("Patient Not Found")
    elif choice==5:
        break
    
    
    


  