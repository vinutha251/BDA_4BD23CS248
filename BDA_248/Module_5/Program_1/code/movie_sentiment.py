from pathlib import Path
from pyspark.sql import SparkSession
base=Path(__file__).resolve().parents[1]
spark=SparkSession.builder.appName("MovieReviewAnalysis").getOrCreate()
df=spark.read.option("header",True).csv((base/"data"/"movie_reviews.csv").resolve().as_uri())
print("ALL MOVIE REVIEWS");df.show(truncate=False)
print("COUNTS BY SENTIMENT");df.groupBy("sentiment").count().orderBy("sentiment").show()
spark.stop()
