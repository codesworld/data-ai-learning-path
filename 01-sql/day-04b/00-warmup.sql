USE sakila;
SELECT VERSION(),DATABASE();
SELECT MIN(rental_date),MAX(rental_date),COUNT(*) FROM rental;
