import requests
import pandas as pd

url='https://jsonplaceholder.typicode.com/users'

response=requests.get(url,timeout=10)

if response.status_code==200:
    users=response.json()
    df=pd.DataFrame(users)

    print(df.head())
    print('dataset shape:',df.shape)

else:
    print("error:",response.status_code)

#DATA INSPECTION

print('\nData Information:')
print(df.info())

print('\nMissing Values:')
print(df.isnull().sum())

print('\nDuplicate Records:')
print(df.duplicated(subset=['id','name','username','email']).sum())

#EXTRACT CITY
df['city']=df['address'].apply(lambda x: x['city'])

#EXTRAVT COMPANY NAME
df['company_name']=df['company'].apply(lambda x: x['name'])

print(df[['name','email','city','company_name']])


#count users by city
city_analysis=df.groupby('city')['id'].count()

print('\nUsers by City:')
print(city_analysis)

most_common_city=df['city'].value_counts().idxmax()
print('\nMost Common City:',most_common_city)


company_analysis=df['company_name'].value_counts()

print('\nUsers by Company:',company_analysis)
print('\nTotal Unique Companies:',df['company_name'].nunique())


#REPORT
total_users=len(df)
total_citites=df['city'].nunique()
total_companies=df['company_name'].nunique()
total_emails=df['email'].nunique()

print('\n---API ANALYTICS REPORT---')

print('total users:',total_users)
print('total cities:',total_citites)
print('total companies:',total_companies)
print('total emails:',total_emails)

#FINAL DATAFRAME

final_df=df[['id','name','username','email','city','company_name']]

print('\nFinal Dataset:')
print(final_df)

print('\nFinal Shape:',final_df.shape)


#EXPORTING

final_df.to_csv('API_User_Analytics_Cleaned.csv',index=False)

print('CSV exported successfully!!!')

#READ EXPORTED FILE

check_df=pd.read_csv('API_User_Analytics_Cleaned.csv')

print('\n---FINAL VALIDATION---')

print('Rows:',check_df.shape[0])
print('Columns:',check_df.shape[1])

print("Missing Values:",check_df.isnull().sum().sum())

print('Duplicated Rows:',check_df.duplicated().sum())

print('\nProject Completed Successfully!!!')