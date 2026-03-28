import mysql.connector

conn = mysql.connector.connect(
    user="root",
    password="Sunil@7577",   
    host="localhost",
    port=3306,         
    database="gietu"        
)

if conn.is_connected():
    print("Connected to MySQL successfully!")

cursor = conn.cursor()

# 1. Find the second highest salary in the table.
cursor.execute("SELECT DISTINCT salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET 1")
second_highest_salary = cursor.fetchone()
print("Second highest salary:", second_highest_salary)

# 2. Find the third highest salary.
cursor.execute("SELECT DISTINCT salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET 2")
third_highest_salary = cursor.fetchone()
print("Third highest salary:", third_highest_salary)

# 3. Display employees who have the second highest salary.
cursor.execute("SELECT * FROM employees WHERE salary = %s", (second_highest_salary,))
employees_with_second_highest = cursor.fetchall()
print("Employees with second highest salary:", employees_with_second_highest)

# 4. Find employees whose salary is greater than their city’s average salary.
cursor.execute("""
    SELECT * FROM employees e
    WHERE e.salary > (SELECT AVG(salary) FROM employees WHERE city = e.city)
""")
employees_above_average = cursor.fetchall()
print("Employees with salary greater than city average:", employees_above_average)

# 5. Display employees who have the same salary as someone else (duplicate salaries).
cursor.execute("""
    SELECT * FROM employees
    WHERE salary IN (SELECT salary FROM employees GROUP BY salary HAVING COUNT(*) > 1)
""")
employees_with_duplicate_salaries = cursor.fetchall()
print("Employees with duplicate salaries:", employees_with_duplicate_salaries)

# 6. Find employees who have unique salaries (no duplicates).
cursor.execute("""
    SELECT * FROM employees
    WHERE salary IN (SELECT salary FROM employees GROUP BY salary HAVING COUNT(*) = 1)
""")
employees_with_unique_salaries = cursor.fetchall()
print("Employees with unique salaries:", employees_with_unique_salaries)

# 7. Display the highest salary for each designation.
cursor.execute("""
    SELECT designation, MAX(salary) FROM employees GROUP BY designation
""")
highest_salary_by_designation = cursor.fetchall()
print("Highest salary for each designation:", highest_salary_by_designation)

# 8. Find the second highest salary for each designation.
cursor.execute("""
    SELECT designation, salary FROM (
        SELECT designation, salary, DENSE_RANK() OVER (PARTITION BY designation ORDER BY salary DESC) as salary_rank
        FROM employees
    ) ranked WHERE salary_rank = 2
""")
second_highest_salary_by_designation = cursor.fetchall()
print("Second highest salary for each designation:", second_highest_salary_by_designation)

# 9. Display employees whose salary is above the average salary of their designation.
cursor.execute("""
    SELECT * FROM employees 
    WHERE e.salary > (SELECT AVG(salary) FROM employees WHERE designation = e.designation)
""")
employees_above_average = cursor.fetchall()
print("Employees with salary above designation average:", employees_above_average)

# 10. Find the total salary of top 3 highest paid employees.
cursor.execute("""
    SELECT SUM(salary) FROM (
        SELECT salary FROM employees ORDER BY salary DESC LIMIT 3) top_salaries
    ) top_salaries
""")
total_salary_top_3 = cursor.fetchone()
print("Total salary of top 3 highest paid employees:", total_salary_top_3)

# 11. Display employees who do not share their city with anyone else.
cursor.execute("""
    SELECT * FROM employees
    WHERE city NOT IN (SELECT city FROM employees GROUP BY city HAVING COUNT(*) > 1)
""")
employees_unique_city = cursor.fetchall()
print("Employees who do not share their city:", employees_unique_city)

# 12. Find the most common designation in the table.
cursor.execute("""
    SELECT designation, COUNT(*) as count FROM employees
    GROUP BY designation ORDER BY count DESC LIMIT 1
""")
most_common_designation = cursor.fetchone()
print("Most common designation:", most_common_designation)

# 13. Display the city with highest total salary.
cursor.execute("""
    SELECT city, SUM(salary) as total_salary FROM employees
    GROUP BY city ORDER BY total_salary DESC LIMIT 1
""")
highest_salary_city = cursor.fetchone()
print("City with highest total salary:", highest_salary_city)

# 14. Find employees who have same designation and same salary.
cursor.execute("""
    SELECT * FROM employees e1
    WHERE EXISTS (SELECT 1 FROM employees e2
                  WHERE e1.designation = e2.designation
                  AND e1.salary = e2.salary
                  AND e1.id <> e2.id)
""")
employees_same_designation_salary = cursor.fetchall()
print("Employees with same designation and same salary:", employees_same_designation_salary)

# 15. Display employees who have salary greater than all employees from 'delhi'.
cursor.execute("""
    SELECT * FROM employees
    WHERE salary > (SELECT MAX(salary) FROM employees WHERE city = 'delhi')
""")
employees_above_delhi = cursor.fetchall()
print("Employees with salary greater than all from Delhi:", employees_above_delhi)

# 16. Update the salary by +10% for all employees earning below average salary. (Write UPDATE query)
cursor.execute("""
    UPDATE employees
    SET salary = salary * 1.1
    WHERE salary < (SELECT AVG(salary) FROM employees)
""")
db.commit()
print("Updated salaries for employees earning below average.")

# 17. Delete employees whose salary is less than the minimum salary of 'doctor' designation.
cursor.execute("""
    DELETE FROM employees
    WHERE salary < (SELECT MIN(salary) FROM employees WHERE designation = 'doctor')
""")
db.commit()
print("Deleted employees with salary less than the minimum of doctors.")

# 18. Create a view that shows employees with salary > 20000.
cursor.execute("""
    CREATE VIEW high_earners AS
    SELECT * FROM employees
    WHERE salary > 20000
""")
print("Created view for employees with salary > 20000.")

# 19. Create a stored query (view) for employees grouped by city with total salary.
cursor.execute("""
    CREATE VIEW city_salary AS
    SELECT city, SUM(salary) as total_salary FROM employees
    GROUP BY city
""")
print("Created view for employees grouped by city with total salary.")

# 20. Rank employees based on salary using RANK() or DENSE_RANK().
cursor.execute("""
    SELECT *, RANK() OVER (ORDER BY salary DESC) as salary_rank FROM employees
""")
ranked_employees= cursor.fetchall()