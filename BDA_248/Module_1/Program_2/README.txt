Install connectors: python3 -m pip install mysql-connector-python pymongo
MySQL server must be running. Set credentials if needed:
export MYSQL_USER=root
export MYSQL_PASSWORD='your_mysql_password'
Run from code/: python3 mysql_operations.py | tee ../output/mysql_output.txt
Start MongoDB server, then run:
python3 mongodb_operations.py | tee ../output/mongodb_output.txt
Comparison: MySQL uses fixed-schema tables and SQL INSERT/SELECT. MongoDB uses flexible BSON documents and collection operations such as bulk upsert/find.
