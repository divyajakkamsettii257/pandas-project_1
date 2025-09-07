import numpy as np
import pandas as pd
df=pd.read_csv('/content/MegaMart_sales.csv')
df_new=pd.read_csv('/content/MegaMart_newsales.csv')
df.info()
df_new.info()
df.head()
df_new.head()
import pandas as pd
megamart_sales=pd.concat([df,df_new])
megamart_sales=pd.concat([df,df_new])
cat_grp=megamart_sales.groupby('Category')
cat_grp
cat_grp['Sales'].sum()
megamart_sales.drop_duplicates(keep="first",inplace=True)
megamart_sales.shape
cat_grp=megamart_sales.groupby('Category')
cat_grp['Sales'].sum()
megamart_sales.head(3)
cat=megamart_sales['Category'].unique()
cat
sub_cat=megamart_sales['Sub-Category'].unique()
sub_cat
max_sales=0
label=""
for i in cat:
  for j in sub_cat:
    curr=megamart_sales[(megamart_sales['Category']==i) & (megamart_sales['Sub-Category']==j)]['Profit'].sum()
    if max_sales<curr:
      print("current",i,j)
      max_sales=curr
      label=i+"-"+j
      print(max_sales,label)
      print("--"*50)
print("final",label)
a="AZ-2011-1029887"
a.split('-')[-1]
a=megamart_sales['Order ID'].str.split("-")
for i in a:
  print(i[-1])
a=megamart_sales.sort_values(by="Sales",ascending=False).head(25)
b=a[a['Category']=='Furniture']
b.shape[0]
#sales>250 and pa=megamrofit>50
max_sales[(megamart_sales['Sales']>250) & (megamart_sales['Profit']>50)]
a.sort_values(by="Sales",ascending=False).head(5)
megamart_sales=megamart_sales[megamart_sales['Profit']>0]
megamart_sales['Profit_Quantity']=megamart_sales['Profit']/megamart_sales['Quantity']
a=megamart_sales.sort_values("Profit_Quantity")
a[a['Category']=="Technology"]