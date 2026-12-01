CREATE DATABASE stockpilot_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

CREATE USER 'stockpilot_app'@'localhost'
IDENTIFIED BY 'StrongPassword123';

GRANT ALL PRIVILEGES ON stockpilot_db.*
TO 'stockpilot_app'@'localhost';


SHOW DATABASES;



/*
-- DROP USER 'stockpilot_app'@'localhost'

SELECT user, host
FROM mysql.user
WHERE user = 'stockpilot_app';



ALTER USER 'stockpilot_app'@'localhost'
IDENTIFIED BY 'StockPilotNew123!';

GRANT ALL PRIVILEGES ON stockpilot_db.*
TO 'stockpilot_app'@'localhost';



CREATE USER 'stockpilot_app'@'localhost'
IDENTIFIED BY 'StockPilotNew123!';

GRANT ALL PRIVILEGES ON stockpilot_db.*
TO 'stockpilot_app'@'localhost';
*/

