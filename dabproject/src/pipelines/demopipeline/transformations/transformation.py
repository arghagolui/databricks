import dlt

@dlt.table
def transformed():
  df = spark.range(10)
  return df

