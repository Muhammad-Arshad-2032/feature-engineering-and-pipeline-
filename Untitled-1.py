
task=[]
print("*********Well come to my project to do app**********")
total_task=int(input("Enter your total task to added "))
for i in range(0,total_task):
        task_name=input(f"Enter the task{i}")
        task.append(task_name)
        print(f"your task are added sucessfully ")
while True:
        operation=input("Enter your opertion ")
        if operation==1:
            add=input("Enter your task to added ")
            task.append(add)
        elif operation==2:
            update=input("Enter the task did you want to uodated ")
            if update in task:
                new=input("Enter the new task ")
                ind=task.index[update]
                ind[task]=new
        elif operation == 3:
             delete=input('Enter the name of the task did you want to delete')
             if delete in task:
                   ind=task.index[delete]
                   del task[ind]
                   print("your task is deleted succsessfully") 
                   break
        elif operation == 4:
            print("colse the program")   
        
        

        

