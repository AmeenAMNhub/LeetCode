-- https://leetcode.com/problems/employee-bonus/
SELECT e.name, b.bonus
FROM Employee AS e
LEFT JOIN Bonus AS b ON b.empId = e.empId
-- Keep employees without a bonus and those below the cutoff.
WHERE b.bonus IS NULL OR b.bonus < 1000;
