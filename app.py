from pyspark import  SparkContext
from pyspark import SparkConf

conf=SparkConf()
conf.setAppName("wordcount")
sc=SparkContext(conf=conf)
linesRdd=sc.textFile("words.txt")
wordsRdd = linesRdd.flatMap(lambda line: line.split(" "))
wordOccurrenceRdd=wordsRdd.map(lambda word:(word,1))
wordCountRdd=wordOccurrenceRdd.reduceByKey(lambda x,y:x+y)
arr=wordCountRdd.collect()
for a in arr:
    print(a[0],a[1])