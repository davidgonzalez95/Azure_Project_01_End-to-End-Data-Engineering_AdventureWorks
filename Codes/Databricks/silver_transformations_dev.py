# Databricks notebook source
from pyspark.sql.functions import *
from pyspark.sql.types import *

# COMMAND ----------

# MAGIC %md
# MAGIC #### INDEX
# MAGIC - ##### 1-Data access using app
# MAGIC - ##### 2-Data loading
# MAGIC - ##### 3-Transformations
# MAGIC - ##### 4-Quick Sales Analysis

# COMMAND ----------

# MAGIC %md
# MAGIC #### 1-DATA ACCESS USING APP (1 of 4)

# COMMAND ----------

spark.conf.set("fs.azure.account.auth.type.awstorageproject01.dfs.core.windows.net", "OAuth")
spark.conf.set("fs.azure.account.oauth.provider.type.awstorageproject01.dfs.core.windows.net", "org.apache.hadoop.fs.azurebfs.oauth2.ClientCredsTokenProvider")
spark.conf.set("fs.azure.account.oauth2.client.id.awstorageproject01.dfs.core.windows.net", "41743896-c96e-4b97-bbe4-79fb73522059")
spark.conf.set("fs.azure.account.oauth2.client.secret.awstorageproject01.dfs.core.windows.net", dbutils.secrets.get(scope="aw-project", key="sp-client-secret"))
spark.conf.set("fs.azure.account.oauth2.client.endpoint.awstorageproject01.dfs.core.windows.net", "https://login.microsoftonline.com/345a4275-d321-49f3-8ae8-c68d0b9fe58d/oauth2/token")

# COMMAND ----------

# MAGIC %md
# MAGIC #### 2-DATA LOADING (2 of 4)

# COMMAND ----------

df_cal = spark.read.format("csv")\
        .option("header", "true")\
        .option("inferSchema",True)\
        .load("abfss://bronze@awstorageproject01.dfs.core.windows.net/AdventureWorks_Calendar")

# COMMAND ----------

df_cus = spark.read.format("csv")\
        .option("header", "true")\
        .option("inferSchema",True)\
        .load("abfss://bronze@awstorageproject01.dfs.core.windows.net/AdventureWorks_Customers")

# COMMAND ----------

df_procat = spark.read.format("csv")\
        .option("header", "true")\
        .option("inferSchema",True)\
        .load("abfss://bronze@awstorageproject01.dfs.core.windows.net/AdventureWorks_Product_Categories")

# COMMAND ----------

df_pro = spark.read.format("csv")\
        .option("header", "true")\
        .option("inferSchema",True)\
        .load("abfss://bronze@awstorageproject01.dfs.core.windows.net/AdventureWorks_Products")

# COMMAND ----------

df_ret = spark.read.format("csv")\
        .option("header", "true")\
        .option("inferSchema",True)\
        .load("abfss://bronze@awstorageproject01.dfs.core.windows.net/AdventureWorks_Returns")

# COMMAND ----------

df_sal = spark.read.format("csv")\
        .option("header", "true")\
        .option("inferSchema",True)\
        .load("abfss://bronze@awstorageproject01.dfs.core.windows.net/AdventureWorks_Sales*")

# COMMAND ----------

df_ter = spark.read.format("csv")\
        .option("header", "true")\
        .option("inferSchema",True)\
        .load("abfss://bronze@awstorageproject01.dfs.core.windows.net/AdventureWorks_Territories")

# COMMAND ----------

df_subcat = spark.read.format("csv")\
        .option("header", "true")\
        .option("inferSchema",True)\
        .load("abfss://bronze@awstorageproject01.dfs.core.windows.net/Product_Subcategories")

# COMMAND ----------

# MAGIC %md
# MAGIC #### 3-TRANSFORMATIONS (3 of 4)

# COMMAND ----------

# MAGIC %md
# MAGIC ##### Calendar Transformation

# COMMAND ----------

df_cal.limit(5).display()

# COMMAND ----------

df_cal = df_cal.withColumn('Year', year(col('Date'))) \
               .withColumn('Month', month(col('Date')))

# COMMAND ----------

df_cal.limit(5).display()

# COMMAND ----------

df_cal.write.format('parquet')\
    .mode('append')\
    .option("path","abfss://silver@awstorageproject01.dfs.core.windows.net/AdventureWorks_Calendar")\
    .save()

# COMMAND ----------

# MAGIC %md
# MAGIC ##### Customers Transformation

# COMMAND ----------

df_cus.limit(5).display()

# COMMAND ----------

df_cus = df_cus.withColumn('fullName', concat_ws(' ', col('Prefix'), col('FirstName'), col('LastName')))

# COMMAND ----------

df_cus.limit(5).display()

# COMMAND ----------

df_cus.write.format('parquet')\
    .mode('append')\
    .option("path","abfss://silver@awstorageproject01.dfs.core.windows.net/AdventureWorks_Customers")\
    .save()

# COMMAND ----------

# MAGIC %md
# MAGIC ##### Product Categories Transformation

# COMMAND ----------

df_procat.display()

# COMMAND ----------

df_procat.write.format('parquet')\
    .mode('append')\
    .option("path","abfss://silver@awstorageproject01.dfs.core.windows.net/AdventureWorks_Product_Categories")\
    .save()

# COMMAND ----------

# MAGIC %md
# MAGIC ##### Product Subcategories Transformation

# COMMAND ----------

df_subcat.limit(5).display()

# COMMAND ----------

df_subcat.write.format('parquet')\
    .mode('append')\
    .option("path","abfss://silver@awstorageproject01.dfs.core.windows.net/AdventureWorks_Product_Subcategories")\
    .save()

# COMMAND ----------

# MAGIC %md
# MAGIC ##### Products Transformation

# COMMAND ----------

df_pro.limit(5).display()

# COMMAND ----------

df_pro = df_pro.withColumn('ProductSKU', split(col('ProductSKU'), '-')[0])\
    .withColumn('ProductName', split(col('ProductName'), ' ')[0])

# COMMAND ----------

df_pro.limit(5).display()

# COMMAND ----------

df_pro.write.format('parquet')\
    .mode('append')\
    .option("path","abfss://silver@awstorageproject01.dfs.core.windows.net/AdventureWorks_Products")\
    .save()

# COMMAND ----------

# MAGIC %md
# MAGIC ##### Returns

# COMMAND ----------

df_ret.limit(5).display()

# COMMAND ----------

df_ret.write.format('parquet')\
    .mode('append')\
    .option("path","abfss://silver@awstorageproject01.dfs.core.windows.net/AdventureWorks_Returns")\
    .save()

# COMMAND ----------

# MAGIC %md
# MAGIC ##### Territories

# COMMAND ----------

df_ter.limit(5).display()

# COMMAND ----------

df_ter.write.format('parquet')\
    .mode('append')\
    .option("path","abfss://silver@awstorageproject01.dfs.core.windows.net/AdventureWorks_Territories")\
    .save()

# COMMAND ----------

# MAGIC %md
# MAGIC ##### Sales

# COMMAND ----------

df_sal.limit(5).display()

# COMMAND ----------

df_sal = df_sal.withColumn('StockDate', to_timestamp('StockDate'))\
    .withColumn('OrderNumber', regexp_replace('OrderNumber', 'S','T'))\
    .withColumn('multiply', col('OrderLineItem')*col('OrderQuantity'))

# COMMAND ----------

df_sal.limit(5).display()

# COMMAND ----------

df_sal.write.format('parquet')\
    .mode('append')\
    .option("path","abfss://silver@awstorageproject01.dfs.core.windows.net/AdventureWorks_Sales")\
    .save()

# COMMAND ----------

# MAGIC %md
# MAGIC #### 4-Quick Sales Analysis (4 of 4)

# COMMAND ----------

df_sal.groupBy('OrderDate').agg(count('OrderNumber').alias('Total Orders')).display()

# COMMAND ----------

df_ter.display()
