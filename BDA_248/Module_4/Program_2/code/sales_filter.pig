sales = LOAD 'data/sales.csv' USING PigStorage(',') AS (sale_id:chararray,product:chararray,amount:double);
high_sales = FILTER sales BY amount > 10000;
ordered_sales = ORDER high_sales BY amount DESC;
DUMP ordered_sales;
