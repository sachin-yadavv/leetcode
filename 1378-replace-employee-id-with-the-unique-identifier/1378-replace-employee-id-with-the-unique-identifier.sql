# Write your MySQL query statement below
select y.unique_id , name from 
Employees e
left join EmployeeUNI y on 
e.id = y.id;