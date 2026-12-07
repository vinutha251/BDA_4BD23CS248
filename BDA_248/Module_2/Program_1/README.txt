Run in Ubuntu/WSL with Hadoop running:
hdfs dfs -mkdir -p /university_assignments/{CSE,ECE,ME}
hdfs dfs -put -f ~/BDA_ASSIGNMENT/Module_2/Program_1/data/cse_assignment.txt /university_assignments/CSE/
hdfs dfs -put -f ~/BDA_ASSIGNMENT/Module_2/Program_1/data/ece_assignment.txt /university_assignments/ECE/
hdfs dfs -ls -R /university_assignments
hdfs dfs -cat /university_assignments/CSE/cse_assignment.txt
hdfs dfs -mkdir -p /university_assignments/archive
hdfs dfs -mv /university_assignments/ECE/ece_assignment.txt /university_assignments/archive/
hdfs dfs -rm /university_assignments/archive/ece_assignment.txt
hdfs dfs -rmdir /university_assignments/archive
