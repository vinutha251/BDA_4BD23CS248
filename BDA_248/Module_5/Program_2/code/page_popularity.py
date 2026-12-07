from pathlib import Path
from pyspark.sql import SparkSession
from pyspark.sql.functions import count,desc
base=Path(__file__).resolve().parents[1]
spark=SparkSession.builder.appName("WebsitePagePopularity").getOrCreate()
df=spark.read.option("header",True).csv((base/"data"/"page_visits.csv").resolve().as_uri())
print("PAGE VISIT LOGS");df.show(truncate=False)
print("TOP FIVE PAGES")
df.groupBy("page").agg(count("*").alias("visits")).orderBy(desc("visits"),"page").limit(5).show()
spark.stop()
