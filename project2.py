import mysql.connector

# connect to the database
con = mysql.connector.connect(
    host="localhost", user="root", password="", database="Company")

def menu():
    # Menu options printed to the user every time menu is called
    print("Welcome to Employee Management Record")
    print("Press ")
    print("1 to Add Employee")
    print("2 to View Employee ")
    print("3 to Modify Employee")
    print("4 to Remove Employee")
    print("5 to Add Dependent")
    print("6 to Remove Dependent")
    print("7 to Add Department")
    print("8 to View Department")
    print("9 to Remove Department")
    print("10 to Add Department Location")
    print("11 to Remove Department Location")
    print("12 to Exit")
     
    # Taking choice from user
    ch = int(input("Enter your Choice "))
    if ch == 1:
        Add_Employ()
         
    elif ch == 2:
        View_Employee()
         
    elif ch == 3:
        Modify_Employee()
         
    elif ch == 4:
        Remove_Employee()

    elif ch == 5:
        Add_New_Dependent()
    
    elif ch == 6:
        Remove_Dependent()

    elif ch == 7:
        Add_New_Department()

    elif ch == 8:
        View_Department()
    
    elif ch == 9:
        Remove_Department()

    elif ch == 10:
        Add_Department_Location()

    elif ch == 11:
        Remove_Department_Location()

    elif ch == 12:
        exit(0)

    else:
        print("Invalid Choice")
        menu()

def check_employee(employee_ssn):
 
    # Query to select all Rows from employee Table
    sql = 'select * from employee where ssn=%s'
 
    # making cursor buffered to make rowcount method work properly
    c = con.cursor(buffered=True)
    data = (employee_ssn,)
 
    # Executing the SQL Query
    c.execute(sql, data)
 
    # rowcount method to find number of rows with given values
    r = c.rowcount
     
    if r == 1:
        return True
    else:
        return False

def Add_Employ(): # Add employee to Employee table
    # Allow users to create new employee record using this menu option.
    # Show proper error message for constraint violations.

    # Get employee ssn as input
    Ssn = input("Enter Employee SSN : ")
 
    # Checking if Employee with given Id
    # Already Exist or Not
    if(check_employee(Ssn) == True):
        print("Employee already exists\nTry Again\n")
        menu()
     
    else:
        # collect data for the new employee
        Fname = input('Enter First Name: ')
        Minit = input('Enter Middle Initial: ')
        Lname = input('Enter Last Name: ')
        Bdate = input('Enter Birthdate: ')
        Address = input('Enter Address: ')
        Sex = input('Enter Sex: ')
        Salary = int(input('Enter salary: '))
        Super_ssn = input('Enter Supervisor SSN: ')
        Dno = int(input('Enter Department Number: '))
        # put employee data into a tuple to be sent to the cursor
        data = (Fname, Minit, Lname, Ssn, Bdate, Address, Sex, Salary, Super_ssn, Dno)
 
        # Inserting Employee details in the Employee Table
        try: # try it first
            sql = 'insert into employee values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)'
            c = con.cursor()
    
            # Executing the SQL Query
            c.execute(sql, data)
        except mysql.connector.Error as e: # catch any errors
            print(f'Error: {e}') # show the error message
            con.rollback() # rolls back any changes to the database if there was an error
            menu() 

        # commit() method to make changes in the table
        con.commit()
        print("Employee Added Successfully ")
        menu()

def View_Employee(Ssn = None, need_menu = True):
    # Check if an ssn has been passed
    if not Ssn:
        # if no ssn has been passed, prompt user for ssn
        Ssn = input('Enter employee SSN: ')

    # create data tuple
    data = (Ssn,)

    # if employee exists, define sql query and execute
    if(check_employee(Ssn) == True):
        sql = '''select e.fname, e.minit, e.lname, e.ssn, 
                e.bdate, e.address, e.sex, e.salary,e.super_ssn,
                e.dno, m.fname as manager_fname, m.lname
                as manager_lname, d.dname as department_name,
                dep.dependent_name as dependent_name
                from
                employee e
                left join employee m on e.super_ssn = m.ssn
                left join department d on e.dno = d.dnumber
                left join dependent dep on e.ssn = dep.essn
                where e.ssn = %s''' # creates a table with employee info and 
        # information about their supervisor, department, and dependents.
        c = con.cursor()

        # execute sql query
        c.execute(sql, data)

        # get all results returned from the query
        employee = c.fetchall()
        
        # if the query returned something, print each field
        if employee:
            print('Fname = ' + employee[0][0])
            print('Minit = ' + employee[0][1])
            print('Lname = ' + employee[0][2])
            print('Ssn = ' + employee[0][3])
            print('Bdate = ' + str(employee[0][4]))
            print('Address = ' + employee[0][5])
            print('Sex = ' + employee[0][6])
            print('Salary = ' + str(employee[0][7]))
            print('Super Ssn = ' + employee[0][8])
            print('Dno = ' + str(employee[0][9]))
            print('Manager Fname = ' + str(employee[0][10]))
            print('Manager Lname = ' + str(employee[0][11]))
            print('Department = ' + str(employee[0][12]))
            
            # since an employee could have multiple dependents, print them all
            for i in range(len(employee)):
                print('Dependent = ' + str(employee[i][13]))

        # commit changes
        con.commit()

        # need_menu is a paramter. other functions call view_employee
        # so sometimes, the menu does not need to be printed.
        if need_menu:
            menu()
    else:
        print('Employee does not exist.')

def Modify_Employee():
    #Ask for employee SSN. Lock the record. Show employee information.
    #Then allow users to update one or more of the following fields: address, sex, salary,
    #super_ssn and Dno.
    Ssn = input('Enter employee SSN: ') # ask for ssn
    data = (Ssn,) # create data tuple

    if(check_employee(Ssn) == True): # check that employee exists
        View_Employee(Ssn, False) # print out employee info

        # lock the record
        sql = 'select * from employee where ssn = %s for update;'
        c = con.cursor(buffered=True)
        c.execute(sql, data)

        selection = 0 # initiate selection criteria for loop

        while selection != 6: # while the user has not exited the loop

            # ask for input and show menu of options
            selection = int(input('select one of the following to update:\n1. Address\n2. Sex\n3.Salary\n4. Super_ssn\n5. Dno\n6. Exit\nEnter Number: '))

            # if / elif / else sequence for modification 
            if selection == 1:
                field = 'address'
                updated_val = input('Enter new address: ')
            elif selection == 2:
                field = 'sex'
                updated_val = input('Enter new sex: ')
            elif selection == 3:
                field = 'salary'
                updated_val = int(input('Enter new salary: '))
            elif selection == 4:
                field = 'super_ssn'
                updated_val = input('Enter new super_ssn: ')
            elif selection == 5:
                field = 'dno'
                updated_val = int(input('Enter new Dno: '))
            elif selection == 6:
                print("Exiting modification\n")
            else:
                print("invalid input")

            # update the data to be put into the sql statement
            data = (updated_val, Ssn)
        
            # update the sql statement with modifications 
            sql = 'UPDATE Employee SET ' + field + ' = %s WHERE ssn = %s;'
            
            # execute and commit the sql command
            c.execute(sql, data)
            con.commit()
        
        # view modified employee
        View_Employee(Ssn, False)

        # show success message
        print()
        print("Employee successfully updated")

        # rolls back locking
        con.rollback()

        # print the menu
        menu()

def Remove_Employee():
    # Ask for employee SSN. Lock employee record. Show employee
    # information. Ask confirmation to delete. If confirmed, remove the employee. If any
    # dependencies exist, show warning message, and ask them to remove the dependencies first.
    # (i.e., resolve referential integrity constraints violations first.)
    
    Ssn = input('Enter employee SSN: ') # get employee ssn
    data = (Ssn,) # set up data for sql statement

    # establish tables and respective headers that might
    # have dependencies 
    possible_tables = ['Dependent', 'Works_on', 'Department']
    possible_headers = ['essn', 'essn', 'mgr_ssn']

    if(check_employee(Ssn) == True): # if employee exists
        View_Employee(Ssn, False) # see the employee info

        # lock the record
        sql = 'select * from employee where ssn = %s for update;'
        c = con.cursor(buffered=True)
        c.execute(sql, data)

        # check for dependencies
        for i in range(len(possible_tables)):
            # check if the employee ssn exists in any of the other tables
            c.execute('SELECT 1 FROM ' + possible_tables[i] + ' WHERE ' + possible_headers[i] +' = %s', data)
            
            dependent_exists = c.fetchone() # get the first returned value

            # if a dependency exists, return from the program
            if dependent_exists:
                print('Dependency Exists. Remove dependency first.')
                return
        
        confirm = input("Confirm deletion: Y/N: ") # confirm deletion

        if confirm == 'Y' or confirm == 'y': # check user input
            sql = 'delete from employee where ssn = %s' # delete employee sql 
            c.execute(sql, data) # execute the sql command
            con.commit() # commit changes
            print("Employee successfully removed.") # show success statement
        else: 
            print('Deletion aborted, returning to menu') # show exit message
            menu() # print the menu
            return # return from function
        menu() # print menu

def Add_New_Dependent():
    # Ask for employee SSN. Lock employee record. Show all
    # dependents. Ask for new dependent information and create a new dependent record.
    Ssn = input('Enter employee SSN: ') # get employee ssn
    data = (Ssn,)

    if(check_employee(Ssn) == True): # check if employee exists

        # lock the record
        sql = 'select * from employee where ssn = %s for update;'
        c = con.cursor(buffered=True)
        c.execute(sql, data)

        # get current dependents
        sql = 'select * from dependent where essn = %s;'
        c.execute(sql, data)

        # fetch and print out the current dependents
        dependents = c.fetchall()
        for dependent in dependents:
            print(dependent)
        
        print()

        print('Enter new dependent information:')

        # get new dependent information
        fname = input("Dependent first name: ")
        sex = input("Dependent sex: ")
        bdate = input("Dependent birth date (YYYY-MM-DD): ")
        relationship = input("Relationship: ")

        # sql statement to insert the new dependent into the DB
        sql = 'insert into dependent values (%s, %s, %s, %s, %s)'

        # create the data to be passed in the execute statement
        data = (Ssn, fname, sex, bdate, relationship)
        c.execute(sql, data) # execute the sql statement with new data
        con.commit() # commit the changes
        print(f'successfully added {fname} as a dependent')

        menu()
        

def Remove_Dependent():
    # Ask for employee SSN. Lock employee record. Show all
    # dependents. Ask for name of dependent to be removed. Remove the dependent.

    Ssn = input('Enter employee SSN: ') # get employee ssn
    data = (Ssn,)

    if(check_employee(Ssn) == True): # if employee exists
        sql = 'select * from employee where ssn = %s for update;' # lock the record
        c = con.cursor(buffered=True)
        c.execute(sql, data) # execute the sql statement to lock

        # get all dependents from the current employee
        sql = 'select * from dependent where essn = %s;'
        c.execute(sql, data)

        # fetch all returned dependents and print them out
        dependents = c.fetchall()
        for dependent in dependents:
            print(dependent)
        
        print()

        # get user input for name of dependent they want to remove
        to_remove = input("Type name of dependent to remove: ")

        # sql statement to delete specified dependent by name
        sql = 'delete from dependent where essn = %s and dependent_name = %s;'
        data = (Ssn, to_remove) # create the data to be passed into the sql 

        c.execute(sql, data) # execute the sql statement
        print(f'successfully removed {to_remove} as a dependent.')

        con.commit() # commit the changes
        menu()



def Add_New_Department():
    # Allow users to create new department record using this menu
    # option. Show proper error message for constraint violations.

    # get user input for the new department 
    dname = input('enter the department name: ')
    dnumber = int(input('enter the department number: '))
    mgr_ssn = input('Enter manager SSN: ')
    mgr_start_date = input('Enter mgr start date (YYYY-MM-DD): ')

    # try to insert the department into the database
    try:
        c = con.cursor()
        sql = 'insert into department values (%s, %s, %s, %s)' # sql statement to insert
        data = (dname, dnumber, mgr_ssn, mgr_start_date) # data for insert from input
        c.execute(sql, data)
        
    # catch any errors and print them out. 
    except mysql.connector.Error as e:
        con.rollback() # rollback executed statement in case of error
        print(f'Error: {e}')

    con.commit() # commit changes

    menu()

def View_Department():
    # Ask for Dnumber. Show list of departments, their manager’s name,
    # and all department locations.

    # get department number from user
    dnum = int(input('Enter the department number you want to view: '))

    data = (dnum,)

    # sql statement to get department name and manager info
    sql = '''select d.dname, e.fname, e.minit, e.lname
            from department d
            inner join employee e on d.mgr_ssn = e.ssn
            where d.dnumber = %s;'''
    
    # sql statement to get department location
    sql2 = '''select dlocation from dept_locations
                join department on dept_locations.dnumber
                = department.dnumber 
                where department.dnumber = %s'''

    # try to execute the viewing of the department
    try:
        c = con.cursor()
        c.execute(sql, data) # execute first sql statement

        results = c.fetchall() # save the results
 
        c.execute(sql2,data) # execute the second sql statement
        locations = c.fetchall() # save the results for the locations
    
        if results:
            print("Department: " + str(results[0][0])) # get department name
            print("Manager: " + str(results[0][1]) + " " + str(results[0][2]) + '. ' + str(results[0][3])) # get manager info
            print("Locations: ", end='')
            # print out all of the department locations from the second results
            for i in range(len(locations)):
                print(locations[i][0],end=' ')
            print()
        else: # if no results returned, print message
            print("Invalid Department Number")

    except mysql.connector.Error as e: # catch and print out errors
        print(f'Error: {e}')
        con.rollback()

    menu()

def Remove_Department():
    # Ask for Dnumber. Lock department record. Show department
    # information. Ask confirmation to delete this department. If confirmed, removed the
    # department. If any dependencies exist, show warning message, and ask them to remove the
    # dependencies first. (i.e., resolve referential integrity constraints violations first.)

    dnum = int(input('Enter the department number you want to remove: '))

    data = (dnum,)

    #Lock the record
    sql = 'select * from department where dnumber = %s for update;'
    c = con.cursor()

    #execute the record locking
    c.execute(sql,data)

    department = c.fetchone() # Get the department returned from query
    if department:
        # print department info
        print('Department Information:')
        print(f'Department Number: {department[0]}')
        print(f'Department Name: {department[1]}')
        print(f'Manager SSN: {department[2]}')
    else:
        # if no such department, show error message
        print(f'No department found with Department Number {dnum}')

    # list of possible tables and respective headers with dependencies
    possible_tables = ['dept_locations', 'project']
    possible_headers = ['Dnumber', 'dnum']

    # loop through the posibilities to detect possible dependencies
    for i in range(len(possible_tables)):
        c.execute('SELECT 1 FROM ' + possible_tables[i] + ' WHERE ' + possible_headers[i] +' = %s', data)
        dependent_exists = c.fetchone() # get results from query looking for department in other tables
        if dependent_exists: # if one exists, print error message
            print('Dependency Exists. Remove dependency first.')
            return
    # Get confirmation of deletion
    confirm = input("Confirm deletion: Y/N: ")

    # check the user input 
    if confirm == 'Y' or confirm == 'y':
        sql = 'delete from department where dnumber = %s' # delete the department
        c.execute(sql, data) # execute the query
        con.commit() # commit changes
        print("department successfully removed.")
    else:
        print('Deletion aborted, returning to menu')
        menu()
        return
    menu()


    pass

def Add_Department_Location():
    # Ask for Dnumber. Lock department record. Show all
    # locations. Ask for new location and create a new location record.

    # get the department number from the user
    dnum = int(input('Enter the department number you want to add a location for: '))

    data = (dnum,)

    c = con.cursor(buffered=True)

    # lock the record
    sql = 'select * from department where dnumber = %s for update;'

    c.execute(sql,data)

    # sql statement to get department locations for specific dnum
    sql = 'select dlocation from dept_locations where dnumber = %s;'

    c.execute(sql,data)

    # Get all the locations
    locations = c.fetchall()
    # print out the locations
    print('Locations: ')
    for i in range(len(locations)):
        print(locations[i][0])

    # get user input for new location name
    new_loc = input("Enter name of new location: ")

    # sql statement to insert new location into dept_locations
    sql = 'insert into dept_locations values(%s, %s)'
    data = (dnum, new_loc)
    c.execute(sql,data) # execute sql statement with data from user

    con.commit() # commit changes

    print("New location added successfully.")

    menu()


def Remove_Department_Location():
    # Ask for Dnumber. Lock department record. Show all
    # locations. Ask for location to be removed. Remove the location

    # Get department number input from user
    dnum = int(input('Enter the department number you want to delete a location for: '))

    data = (dnum,)

    c = con.cursor(buffered=True)

    # Lock the record
    sql = 'select * from department where dnumber = %s for update;'

    c.execute(sql,data)

    # sql statement to select all locations for specific department number
    sql = 'select dlocation from dept_locations where dnumber = %s;'

    c.execute(sql,data) # execute sql statement
 
    locations = c.fetchall() # get all the locations returned from query

    # print out the locations
    print('Locations: ')
    for i in range(len(locations)):
        print(locations[i][0])

    # get location from user to remove
    remove_loc = input('Enter the location you want to delete: ')

    # sql statement to delete that location from dept_locations
    sql = 'delete from dept_locations where dlocation = %s and dnumber = %s;'

    data = (remove_loc,dnum)

    c.execute(sql,data) # execute sql statement with user data

    con.commit() # commit changes to the database

    print("Department location successfully removed.")

    menu()

if __name__ == "__main__":
    menu()