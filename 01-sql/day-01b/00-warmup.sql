USE Chinook;
SELECT VERSION(),DATABASE();
SELECT CustomerId,Company,Email FROM Customer ORDER BY CustomerId LIMIT 5;
