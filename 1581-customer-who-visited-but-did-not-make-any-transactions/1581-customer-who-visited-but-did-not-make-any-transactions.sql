-- https://leetcode.com/problems/customer-who-visited-but-did-not-make-any-transactions/
SELECT v.customer_id, COUNT(*) AS count_no_trans
FROM Visits AS v
LEFT JOIN Transactions AS t ON t.visit_id = v.visit_id
-- Keep visits that did not match a transaction.
WHERE t.visit_id IS NULL
GROUP BY v.customer_id;
