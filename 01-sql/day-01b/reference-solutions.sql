-- Run 00-warmup.sql in a fresh connection, then execute these in order.
USE Chinook;

-- E01. Show raw and trimmed company values by customer.
-- Keep every original ID.
SELECT CustomerId,Company,TRIM(Company) AS trimmed
FROM Customer
ORDER BY CustomerId;

-- E02. Turn blank company names into NULL and display Unknown for missing names.
-- Test with a string containing three spaces as well.
SELECT CustomerId,COALESCE(NULLIF(TRIM(Company),''),'Unknown') AS company_label
FROM Customer
ORDER BY CustomerId;

-- E03. Build a lowercase email key alongside the original.
-- Check the domain and preserve the original spelling.
SELECT CustomerId,Email,LOWER(TRIM(Email)) AS email_key
FROM Customer
ORDER BY CustomerId;

-- E04. Extract the domain following the last @.
-- Spot-check one address manually.
SELECT CustomerId,SUBSTRING_INDEX(Email,'@',-1) AS domain_name
FROM Customer
ORDER BY CustomerId;

-- E05. Return email candidates with missing or malformed separators.
-- A simple regex checks shape only.
SELECT CustomerId,Email
FROM Customer
WHERE Email IS NULL OR NOT REGEXP_LIKE(Email,'^[^@[:space:]]+@[^@[:space:]]+[.][^@[:space:]]+$')
ORDER BY CustomerId;

-- E06. Strip non-digits from phone numbers for comparison.
-- Keep leading zeroes and missing values.
SELECT CustomerId,Phone,REGEXP_REPLACE(Phone,'[^0-9]','') AS digits
FROM Customer
ORDER BY CustomerId;

-- E07. Collapse repeated spaces in a sample city label.
-- Expect New York.
SELECT REGEXP_REPLACE(TRIM('  New    York  '),'[[:space:]]+',' ') AS clean_city;

-- E08. Read a campaign source and a missing key from JSON.
-- An absent path yields SQL NULL.
SELECT JSON_UNQUOTE(JSON_EXTRACT('{"source":"web"}','$.source')) AS channel,JSON_EXTRACT('{}','$.source') AS absent;
