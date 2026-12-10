-- LeetCode 175: Combine Two Tables
-- https://leetcode.com/problems/combine-two-tables/
-- Keep every person, even when no matching address exists.
-- For an unmatched person, the LEFT JOIN returns NULL for city and state.
SELECT p.firstName, p.lastName, a.city, a.state
FROM Person AS p
LEFT JOIN Address AS a
    ON a.personId = p.personId;
