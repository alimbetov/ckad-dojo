-- Run once, in a new disposable Oracle schema.
SET SERVEROUTPUT ON
CREATE TABLE dojo_employee (
  employee_id NUMBER PRIMARY KEY,
  department_id NUMBER NOT NULL,
  salary NUMBER(10,2)
);
INSERT INTO dojo_employee VALUES (1, 10, 1000);
INSERT INTO dojo_employee VALUES (2, 10, NULL);
INSERT INTO dojo_employee VALUES (3, 20, 2000);
COMMIT;
-- Expected: 10, 2, 1
SELECT department_id, COUNT(*) AS employees, COUNT(salary) AS paid
FROM dojo_employee
GROUP BY department_id
HAVING COUNT(*) > 1;
-- Expected: 3000
DECLARE
  v_total NUMBER;
BEGIN
  SELECT SUM(salary) INTO v_total FROM dojo_employee;
  DBMS_OUTPUT.PUT_LINE(v_total);
END;
/
