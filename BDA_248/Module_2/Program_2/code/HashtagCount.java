import java.io.IOException;
import java.util.StringTokenizer;
import java.util.Locale;
import org.apache.hadoop.conf.Configuration;
import org.apache.hadoop.fs.Path;
import org.apache.hadoop.io.IntWritable;
import org.apache.hadoop.io.Text;
import org.apache.hadoop.mapreduce.Job;
import org.apache.hadoop.mapreduce.Mapper;
import org.apache.hadoop.mapreduce.Reducer;
import org.apache.hadoop.mapreduce.lib.input.FileInputFormat;
import org.apache.hadoop.mapreduce.lib.output.FileOutputFormat;
public class HashtagCount {
 public static class Map extends Mapper<Object,Text,Text,IntWritable>{
  private final Text word=new Text(); private static final IntWritable ONE=new IntWritable(1);
  public void map(Object key,Text value,Context c)throws IOException,InterruptedException{
   StringTokenizer it=new StringTokenizer(value.toString());
   while(it.hasMoreTokens()){String t=it.nextToken().toLowerCase(Locale.ROOT).replaceAll("[^#a-z0-9_]","");
    if(t.matches("#[a-z0-9_]+")){word.set(t);c.write(word,ONE);}}
  }}
 public static class Reduce extends Reducer<Text,IntWritable,Text,IntWritable>{
  private final IntWritable result=new IntWritable();
  public void reduce(Text k,Iterable<IntWritable> vals,Context c)throws IOException,InterruptedException{
   int n=0;for(IntWritable v:vals)n+=v.get();result.set(n);c.write(k,result);
  }}
 public static void main(String[] a)throws Exception{
  if(a.length!=2){System.err.println("Usage: HashtagCount input output");System.exit(2);}
  Job j=Job.getInstance(new Configuration(),"hashtag count");j.setJarByClass(HashtagCount.class);
  j.setMapperClass(Map.class);j.setCombinerClass(Reduce.class);j.setReducerClass(Reduce.class);
  j.setOutputKeyClass(Text.class);j.setOutputValueClass(IntWritable.class);
  FileInputFormat.addInputPath(j,new Path(a[0]));FileOutputFormat.setOutputPath(j,new Path(a[1]));
  System.exit(j.waitForCompletion(true)?0:1);
 }}
