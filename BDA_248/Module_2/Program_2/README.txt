Upload input: hdfs dfs -mkdir -p /hashtag_input
hdfs dfs -put -f ~/BDA_ASSIGNMENT/Module_2/Program_2/data/posts.txt /hashtag_input/
Compile:
cd ~/BDA_ASSIGNMENT/Module_2/Program_2/code
mkdir -p build
javac -classpath "$(hadoop classpath)" -d build HashtagCount.java
jar -cvf hashtagcount.jar -C build .
Run:
hdfs dfs -rm -r -f /hashtag_output
hadoop jar hashtagcount.jar HashtagCount /hashtag_input /hashtag_output
Display: hdfs dfs -cat /hashtag_output/part-r-00000
