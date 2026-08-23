# -*- coding: utf-8 -*-
"""
Created on Wed Aug 12 20:50:47 2026

@author: Aryan Chawan
"""
###########################################
#######    Synchrony Hackathon    #########
###########################################

# Importing Libraries
import pandas as pd
from matplotlib import pyplot as plt
import seaborn as sns
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score
from sklearn.cluster import KMeans
from sklearn.cluster import DBSCAN
from sklearn.neighbors import NearestNeighbors
from sklearn.decomposition import PCA
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.tree import DecisionTreeClassifier

########################################
# Importing Data
########################################
# In transaction data there is category and payment type 
transaction_data = pd.read_csv("C:\\Users\\Aryan Chawan\\Desktop\\Synchrony Analytics Hackathon Case Study - NMIMS Mumbai\\Synchrony Analytics Hackathon Case Study - NMIMS Mumbai\\Transaction Data.csv")
customer_data = pd.read_csv("C:\\Users\\Aryan Chawan\\Desktop\\Synchrony Analytics Hackathon Case Study - NMIMS Mumbai\\Synchrony Analytics Hackathon Case Study - NMIMS Mumbai\\Customer Data.csv")
category_data = pd.read_csv("C:\\Users\\Aryan Chawan\\Desktop\\Synchrony Analytics Hackathon Case Study - NMIMS Mumbai\\Synchrony Analytics Hackathon Case Study - NMIMS Mumbai\\Category Code.csv")
payment_data = pd.read_csv("C:\\Users\\Aryan Chawan\\Desktop\\Synchrony Analytics Hackathon Case Study - NMIMS Mumbai\\Synchrony Analytics Hackathon Case Study - NMIMS Mumbai\\Payment Code.csv")
########################################
# Data Preprocessing
########################################


# Merging Category Data into Transaction data
transaction_data = transaction_data.merge(
    category_data,
    on='Category_Code',
    how='left'
)


# Meringing Payemnt Data into Transaction Data 
transaction_data = transaction_data.merge(
    payment_data,
    on='Payment_Code',
    how='left'
)

transaction_data = transaction_data.rename(columns={'Payment_Method': 'Payment Method'})

customer_data['Customer_ID'].duplicated().sum()
transaction_data['Transaction_ID'].duplicated().sum()
# There are no duplicate customers in the dataset and no duplicate Transaction Id in Transaction Dataset'

# Checked Data Type
transaction_data.dtypes
customer_data.dtypes

# Changed the Credit Card Open and Closed date to date and time format
customer_data['Credit_Card_Open_Date']=pd.to_datetime(customer_data['Credit_Card_Open_Date'])
customer_data['Credit_Card_Closed_Date']=pd.to_datetime(customer_data['Credit_Card_Closed_Date'])
transaction_data['Transaction_Date'] = pd.to_datetime(transaction_data['Transaction_Date'])

sales = (
    transaction_data[transaction_data['Transaction_Type'] == 'Sale']
    .groupby('Customer_ID')['Transaction_Amount']
    .sum()
)

# Adding a Sales column
customer_data['Sales'] = (
    customer_data['Customer_ID']
    .map(sales)
    .fillna(0)
)
customer_data.dtypes
customer_data[customer_data['Sales'] == 0]['Customer_ID'].count()
# There are 11 customers who have not bought anything from XYZ.inc

returns = (
    transaction_data[transaction_data['Transaction_Type'] == 'Return']
    .groupby('Customer_ID')['Transaction_Amount']
    .sum()
)

# Adding a return column
customer_data['Returns'] = (
    customer_data['Customer_ID']
    .map(returns)
    .fillna(0)
)
customer_data['Returns'].isna().sum()

# Number of Transactions column
transaction_count = (
    transaction_data[transaction_data['Transaction_Type'] == 'Sale']
    .groupby('Customer_ID')['Number_of_Transactions']
    .sum()
)

customer_data['Number_of_Transactions'] = (
    customer_data['Customer_ID']
    .map(transaction_count)
    .fillna(0)
)

# Recent transaction column (Recency)
recent_transaction = (
    transaction_data
    .groupby('Customer_ID')['Transaction_Date']
    .max()
)

customer_data['Recent_Transaction_Date'] = (
    customer_data['Customer_ID']
    .map(recent_transaction)
)
customer_data['Recent_Transaction_Date'] = pd.to_datetime(customer_data['Recent_Transaction_Date'])

# Average Transaction Value 
customer_data['Avg_Transaction_Value'] = customer_data['Sales'] / customer_data['Number_of_Transactions']

customer_data['Recent_Transaction_Date'].min()
customer_data['Recent_Transaction_Date'].max()



# Transactions done by ABC Bank Credit Card in XYZ.inc
sales = (
    transaction_data[
        (transaction_data['Transaction_Type'] == 'Sale') &
        (transaction_data['Payment Method'] == 'ABC Bank Credit Card')
    ]
    .groupby('Customer_ID')['Transaction_Amount']
    .sum()
    .fillna(0)
)

customer_data['Sales_ABC_Card'] = (
    customer_data['Customer_ID']
    .map(sales)
    .fillna(0)
)

customer_data['SoW'] = customer_data['Sales_ABC_Card'] / customer_data['Sales']

# Customer Cerdit Card Usage in Percentage
customer_data['Credit_Utilization'] = (
    customer_data['Sales_ABC_Card'] /
    customer_data['Credit_Card_Limit']
) 
customer_data['Credit_Utilization'] = customer_data['Credit_Utilization']

customer_data['Credit_Usage_Category'] = pd.cut(
    customer_data['Credit_Utilization'],
    bins=[-float('inf'), 30, 70, float('inf')],
    labels=['Low Usage', 'Medium Usage', 'High Usage']
)

customer_data['Credit_Usage_Category'] = pd.qcut(
    customer_data['Credit_Utilization'],
    q=3,
    labels=['Low Usage', 'Medium Usage', 'High Usage'],
)
customer_data['Credit_Usage_Category'].value_counts()
customer_data['Credit_Usage_Category'].isna().sum()

customer_data.isna().sum()

transaction_data['Year'] = transaction_data['Transaction_Date'].dt.year

transaction_data['Month'] = transaction_data['Transaction_Date'].dt.month
########################################
# Exploratory Data Analysis
########################################

transaction_data['Transaction_Date'].max()
transaction_data['Transaction_Date'].min()
# The Transaction is of 2 year from 1/08/2024 to 31/07/2026


customer_data['Sales'].sum()
# There is a net sale of 1222651282.0. This is without subtracting return
# If we subtract return some values are coming to be negative. AS there are no sale transaction data for the returned category 

customer_data['Credit_Card_Open_Date'].isna().sum()
# There are 6836 customers who do not have ABC credit card.


# Customers using cards period in days
customer_data['CX_Days'] = np.where(
    customer_data['Credit_Card_Open_Date'] > pd.Timestamp('2026-07-31'),
    0,
    np.where(
        customer_data['Credit_Card_Closed_Date'].notna(),
        (
            customer_data['Credit_Card_Closed_Date'] -
            customer_data['Credit_Card_Open_Date']
        ).dt.days,
        (
            pd.Timestamp('2026-07-31') -
            customer_data['Credit_Card_Open_Date']
        ).dt.days
    )
)

customer_data['CX_Days'] = customer_data['CX_Days'].fillna(0)

# Customer with Active ABC co-branded Credit Card
customer_data['Cx_Active'] = np.where(
    customer_data['Recent_Transaction_Date'] < 
    pd.Timestamp('2025-07-31'),
    0,
    1
)                            
customer_data['Cx_Active'].value_counts()
# Active      22666
# Inactive    22334
# There are 22334 customers who has not bought from last 1 year

customer_data['Active_Card'] = (
    customer_data['Credit_Card_Open_Date'].notna() &
    customer_data['Credit_Card_Closed_Date'].isna()
).astype(int)
customer_data['Active_Card'].value_counts()
# There are 30500 active cards and 14500 inactive cards

customer_data['Has_Credit_Card'] = (
    customer_data['Credit_Card_Open_Date'].notna()
).astype(int)
customer_data['Has_Credit_Card'].value_counts()
# There are 6836 customer who do not have credit card

# So there are 14500 - 6836 = 7664 customers who has deactivated their cards


active_prime_customers = customer_data[
    (customer_data['Cx_Active'] == 1) &
    (customer_data['Active_Card'] == 1) &
    (customer_data['Membership_Type'] == 'Prime')
]

active_prime_customers['Customer_ID'].count()
# There 9199 who are active has a active credit card and has Prime membership

# 
active_non_prime_customers = customer_data[
    (customer_data['Cx_Active'] == 1) &
    (customer_data['Active_Card'] == 1) &
    (customer_data['Membership_Type'] == 'Non-Prime')
]
active_non_prime_customers['Customer_ID'].count()
# There are 6201  who are active has a active credit card but do not has Prime membership

deactive_prime_customers = customer_data[
    (customer_data['Cx_Active'] == 1) &
    (customer_data['Active_Card'] == 0) &
    (customer_data['Membership_Type'] == 'Prime')
]
deactive_prime_customers['Customer_ID'].count()
# There are 4368 customers who have been deactivated thier cards and was having prime membership

deactive_non_prime_customers = customer_data[
    (customer_data['Cx_Active'] == 1) &
    (customer_data['Active_Card'] == 0) &
    (customer_data['Membership_Type'] == 'Non-Prime')
]
deactive_non_prime_customers['Customer_ID'].count()
# There are 2898 customers who hace deactivated their cards and was not having the prime membership

notbought_active_prime_customers = customer_data[
    (customer_data['Cx_Active'] == 0) &
    (customer_data['Active_Card'] == 1) &
    (customer_data['Membership_Type'] == 'Prime')
]
notbought_active_prime_customers['Customer_ID'].count()
# There are 9055 customers who has not bought from a year but has a active card and a prime membership

notbought_notactive_prime_customers = customer_data[
    (customer_data['Cx_Active'] == 0) &
    (customer_data['Active_Card'] == 0) &
    (customer_data['Membership_Type'] == 'Prime')
]
notbought_notactive_prime_customers['Customer_ID'].count()
# There are 4349 customers who is not bought from a year and has also deactivated his card but having a prime membership

nocard_prime_customers = customer_data[
    (customer_data['Cx_Active'] == 1) &
    (customer_data['Has_Credit_Card'] == 0) &
    (customer_data['Membership_Type'] == 'Prime')
]
nocard_prime_customers['Customer_ID'].count()
# There are 2096 customers who area active not has credit card but hace Prime membership 

nocard_nonprime_customers = customer_data[
    (customer_data['Cx_Active'] == 1) &
    (customer_data['Has_Credit_Card'] == 0) &
    (customer_data['Membership_Type'] == 'Non-Prime')
]
nocard_nonprime_customers['Customer_ID'].count()


notactive_deactivecard_customers = customer_data[
    (customer_data['Cx_Active'] == 0) &
    (customer_data['Active_Card'] == 0) &
    (customer_data['Has_Credit_Card'] == 0)
]
notactive_deactivecard_customers['Customer_ID'].count()


notactive_activecard_customers = customer_data[
    (customer_data['Cx_Active'] == 0) &
    (customer_data['Active_Card'] == 1)
]
notactive_activecard_customers['Customer_ID'].count()
# 15100 customer who are not active and has a active credit card 

notactive_activecard_prime_customers = customer_data[
    (customer_data['Cx_Active'] == 0) &
    (customer_data['Active_Card'] == 1) &
    (customer_data['Has_Credit_Card'] == 1) &
    (customer_data['Membership_Type'] == 'Prime')
]
notactive_activecard_prime_customers['Customer_ID'].count()


notactive_activecard_notprime_customers = customer_data[
    (customer_data['Cx_Active'] == 0) &
    (customer_data['Active_Card'] == 1) &
    (customer_data['Has_Credit_Card'] == 1) &
    (customer_data['Membership_Type'] == 'Non-Prime')
]
notactive_activecard_notprime_customers['Customer_ID'].count()

notactive_deactivecard_notprime_customers = customer_data[
    (customer_data['Cx_Active'] == 0) &
    (customer_data['Active_Card'] == 0) &
    (customer_data['Has_Credit_Card'] == 1) &
    (customer_data['Membership_Type'] == 'Non-Prime')
]
notactive_deactivecard_notprime_customers['Customer_ID'].count()

notactive_deactivecard_prime_customers = customer_data[
    (customer_data['Cx_Active'] == 0) &
    (customer_data['Active_Card'] == 0) &
    (customer_data['Has_Credit_Card'] == 1) &
    (customer_data['Membership_Type'] == 'Prime')
]
notactive_deactivecard_prime_customers['Customer_ID'].count()

notactive_nocard_prime_customers = customer_data[
    (customer_data['Cx_Active'] == 0) &
    (customer_data['Active_Card'] == 0) & 
    (customer_data['Has_Credit_Card'] == 0) &
    (customer_data['Membership_Type'] == 'Prime')
]
notactive_nocard_prime_customers['Customer_ID'].count()

notactive_nocard_nonprime_customers = customer_data[
    (customer_data['Cx_Active'] == 0) &
    (customer_data['Active_Card'] == 0) &
    (customer_data['Has_Credit_Card'] == 0) &
    (customer_data['Membership_Type'] == 'Non-Prime')
]
notactive_nocard_nonprime_customers['Customer_ID'].count()


## List of customer who has return data but not any sale data

sales_customers = set(
    transaction_data.loc[
        transaction_data['Transaction_Type'] == 'Sale',
        'Customer_ID'
    ]
)

return_only_customers = transaction_data[
    (transaction_data['Transaction_Type'] == 'Return') &
    (~transaction_data['Customer_ID'].isin(sales_customers))
]

return_only_customers['Customer_ID'].nunique()



##############################################################################

# The below codes are for getting the total transaction after removing the valid return transaction from the data
transaction_data.dtypes

transaction_data = transaction_data.sort_values(
    ['Customer_ID', 'Category', 'Transaction_Date', 'Transaction_ID']
).copy()

# Calculate cumulative Sales before each transaction
transaction_data['Cumulative_Sales'] = (
    transaction_data
    .assign(
        Sale_Amount=lambda x: x['Transaction_Amount'].where(
            x['Transaction_Type'] == 'Sale',
            0
        )
    )
    .groupby(['Customer_ID', 'Category'])['Sale_Amount']
    .cumsum()
)

# Calculate cumulative Returns before each transaction
transaction_data['Cumulative_Returns'] = (
    transaction_data
    .assign(
        Return_Amount=lambda x: x['Transaction_Amount'].where(
            x['Transaction_Type'] == 'Return',
            0
        )
    )
    .groupby(['Customer_ID', 'Category'])['Return_Amount']
    .cumsum()
)

# Remove current transaction from the cumulative values
transaction_data['Previous_Sales'] = (
    transaction_data['Cumulative_Sales']
    - transaction_data['Transaction_Amount'].where(
        transaction_data['Transaction_Type'] == 'Sale',
        0
    )
)

transaction_data['Previous_Returns'] = (
    transaction_data['Cumulative_Returns']
    - transaction_data['Transaction_Amount'].where(
        transaction_data['Transaction_Type'] == 'Return',
        0
    )
)

# Amount of previous sales still available to cover a return
transaction_data['Available_Sales'] = (
    transaction_data['Previous_Sales']
    - transaction_data['Previous_Returns']
)

transaction_data['Has_Previous_Sale'] = (
    (transaction_data['Transaction_Type'] == 'Return') &
    (
        transaction_data['Available_Sales']
        >= transaction_data['Transaction_Amount']
    )
)

# Start everything at zero
transaction_data['Net_Amount'] = 0.0

# All Sale transactions are positive
sale_condition = (
    transaction_data['Transaction_Type'] == 'Sale'
)

transaction_data.loc[
    sale_condition,
    'Net_Amount'
] = transaction_data.loc[
    sale_condition,
    'Transaction_Amount'
]

# Only valid Returns are negative
valid_return = (
    (transaction_data['Transaction_Type'] == 'Return') &
    (transaction_data['Has_Previous_Sale'] == True)
)

transaction_data.loc[
    valid_return,
    'Net_Amount'
] = -transaction_data.loc[
    valid_return,
    'Transaction_Amount'
]

    
    
# Calculate total net transaction for each customer
total_transaction = (
    transaction_data
    .groupby('Customer_ID')['Net_Amount']
    .sum()
    .reset_index(name='Total_Transaction')
)

# Remove existing column if it already exists
customer_data.drop(
    columns=['Total_Transaction'],
    errors='ignore',
    inplace=True
)

# Merge with customer_data
customer_data = customer_data.merge(
    total_transaction,
    on='Customer_ID',
    how='left'
)

# Customers with no transactions get 0
customer_data['Total_Transaction'] = (
    customer_data['Total_Transaction']
    .fillna(0)
)    

###############################################################################


### PLOTS 

# 1. Customer segmentation based on Gender and Membership_Type
ax = sns.countplot(
    data=customer_data,
    x='Membership_Type',
    hue='Gender'
)

# Add count labels on bars
for container in ax.containers:
    ax.bar_label(container)

plt.title('Gender Distribution by Membership Type')
plt.xlabel('Membership Type')
plt.ylabel('Number of Customers')
plt.show()
# There are 19430 Males & 7541 Females who has prime membership
# There are 12970 Males & 5059 Females who not have prime membership


transaction_data['Net_Amount'] = transaction_data['Transaction_Amount'].where(
    transaction_data['Transaction_Type'] == 'Sale',
    -transaction_data['Transaction_Amount']
)

# 2. Plot of Total Transactions by Payment Method
# This is for all the Sale tranasction that are done

payment_transactions = (
    transaction_data[
        transaction_data['Transaction_Type'] == 'Sale'
    ]
    .groupby('Payment Method')['Transaction_Amount']
    .sum()
    .sort_values(ascending=False)
)

ax = payment_transactions.plot(
    kind='bar',
    figsize=(10, 6)
)

for container in ax.containers:
    ax.bar_label(
        container,
        fmt='%.0f',
        padding=3
    )

plt.title('Total Transactions by Payment Method')
plt.xlabel('Payment Method')
plt.ylabel('Total Transaction Amount')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()



# 3. Category-wise Net Sales

category_sales = (
    transaction_data
    .groupby('Category')['Net_Amount']
    .sum()
    .sort_values(ascending=False)
)

ax = category_sales.plot(
    kind='bar',
    figsize=(10, 6)
)

# Add labels manually
for i, value in enumerate(category_sales):
    ax.text(
        i,
        value,
        f'{value:,.0f}',
        ha='center',
        va='bottom'
    )

plt.title('Net Sales by Category')
plt.xlabel('Category')
plt.ylabel('Net Sales')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()



customer_data[
    customer_data['Sales'] == 0
][
    ['Customer_ID', 'Sales', 'Number_of_Transactions', 'Avg_Transaction_Value']
]
# There are 11 customers who has not bought anything from the 




customer_count_yearly = (
    transaction_data[
        (transaction_data['Transaction_Type'] == 'Sale') &
        (transaction_data['Category'].isin(['Electronics', 'Grocery']))
    ]
    .groupby(['Month', 'Category'])['Customer_ID']
    .nunique()
    .unstack(fill_value=0)
    .reset_index()
)

print(customer_count_yearly)
    




#################################################
############## OBJECTIVE 1 ######################
#################################################

#################################################
## RFM
#################################################


# Recency 
customer_data['Recency'] = (
    pd.Timestamp('2026-07-31') - customer_data['Recent_Transaction_Date']
).dt.days

np.percentile(
    customer_data['Recency'].dropna(),
    np.arange(10, 101, 10)
)
# Number of days the customer has recently buyed
# [106., 313., 326., 338., 364., 464., 678., 691., 703., 729.]

# R_Score 
customer_data['R_Score'] = pd.qcut(
    customer_data['Recency'],
    q=10,
    labels=range(10, 0, -1),
)

# Frequency
np.percentile(
    customer_data['Number_of_Transactions'].dropna(),
    np.arange(10, 101, 10)
)
# [ 16.,  25.,  36.,  49.,  64.,  81., 121., 144., 225., 900.]

# F_Score 
customer_data['F_Score'] = pd.qcut(
    customer_data['Number_of_Transactions'],
    q=10,
    labels=range(0, 10, 1),
)

## Monetory
np.percentile(
    customer_data['Total_Transaction'].dropna(),
    np.arange(10, 101, 10)
)
# [  9002.698,  13302.364,  17027.206,  20573.844,  24327.04 , 28280.546,  33077.112,  39168.966,  48903.394, 134375.03 ]

# M_Score 
customer_data['M_Score'] = pd.qcut(
    customer_data['Sales'],
    q=10,
    labels=range(0, 10, 1),
)

## Score column
customer_data['RFM Score'] = (customer_data['R_Score'].astype('str') + customer_data['F_Score'].astype('str') + customer_data['M_Score'].astype('str'))


def rfm_segment(row):
    r, f, m = row['R_Score'], row['F_Score'], row['M_Score']
    avg_score = (r + f + m) / 3

    # Best customers
    if r >= 8 and f >= 8 and m >= 8:
        return 'Champions'
    elif f >= 8 and m >= 8:
        return 'Loyal High-Value'
    elif m >= 8 and f >= 6 and r>6:
        return 'Big Spenders'
    elif r >= 8 and f >= 6 and m>6:
        return 'Frequent Buyers'
    elif r >= 7 and avg_score >= 5:
        return 'Promising Customers'
    elif r <= 4 and f >= 6 and m >= 6:
        return 'Occasional Buyers'
    elif r >= 6 and f <= 4 and m <= 4:
        return 'Potential Loyalists'
    elif r <= 4 and f >= 4 and m >= 4:
        return 'At-Risk Loyals'
    elif r <= 4 and f <= 4 and m >= 4:
        return 'Hibernating Customers'
    elif r <= 3 and f <= 3 and m <= 3:
        return 'Lost Customers'
    elif avg_score >= 5:
        return 'Regular Customers'
    else:
        return 'Needs Attention'  

customer_data['RFM Segment'] = customer_data.apply(rfm_segment, axis=1)
customer_data['RFM Segment'].value_counts()

#####################################################
## Another table of Active Customers
#####################################################

# Dataset containing only Active Customers
customer_data2 = customer_data[
    customer_data['Active_Card'] == 1
].copy()


# Converting all the categorical varibles into number
customer_data2 = pd.get_dummies(
    customer_data2,
    columns=['Gender'],
    dtype=int,drop_first=False
)

customer_data2 = pd.get_dummies(
    customer_data2,
    columns=['Membership_Type'],
    dtype=int,drop_first=False
)

customer_data2['SoW'] = customer_data2['Sales_ABC_Card'] / customer_data2['Total_Transaction']


# Creating another dataset for model
customer_data3 = customer_data2[
    [
        'Customer_ID',
        'Age',
        'Gender_Female',
        'Gender_Male',
        'Membership_Type_Non-Prime',
        'Membership_Type_Prime',
        'Credit_Card_Limit',
        'Credit_Card_APR',
        'Number_of_Transactions',
        'CX_Days',
        'R_Score',
        'F_Score',
        'M_Score',
        'SoW'
    ]
].copy()

# Standardization of Variables

columns_to_standardize = [
    'Age',
    'Credit_Card_Limit',
    'Credit_Card_APR',
    'Number_of_Transactions',
    'CX_Days',
    'R_Score',
    'F_Score',
    'M_Score',
    'SoW'
]

scaler = StandardScaler()

customer_data3[columns_to_standardize] = scaler.fit_transform(
    customer_data3[columns_to_standardize]
)


#####################################################
## K-Mean Clustering
#####################################################

X = customer_data3[
    [
        'Age',
        'Gender_Female',
        'Gender_Male',
        'Membership_Type_Non-Prime',
        'Membership_Type_Prime',
        'Credit_Card_Limit',
        'Credit_Card_APR',
        'Number_of_Transactions',
        'CX_Days',
        'R_Score',
        'F_Score',
        'M_Score',
        ]
]


# X is already standardized
wcss = []

# Try different numbers of clusters
for k in range(2, 11):
    kmeans = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )
    
    kmeans.fit(X)
    wcss.append(kmeans.inertia_)

# Elbow curve for knowing the k value 
# Plot Elbow Curve
plt.figure(figsize=(8, 5))
plt.plot(range(2, 11), wcss, marker='o')

plt.xlabel('Number of Clusters (k)')
plt.ylabel('WCSS / Inertia')
plt.title('Elbow Method')
plt.xticks(range(2, 11))
plt.grid(True)

plt.show()

# Silhouette_Score

for k in range(2, 11):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = km.fit_predict(X)
    score = silhouette_score(X, labels)
    print(f"Clusters: {k}, Silhouette Score: {score:.3f}")
# Checked with Elbow - from graph it looks like k value is 4 but conformed with Silhouette Score it is giving as it is better for 2 

# For k = 2
k = 2  # change this based on elbow graph result
kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
customer_data3['Cluster'] = kmeans.fit_predict(X)
customer_data2['Cluster'] = kmeans.fit_predict(X)
# Step 8: Bring SoW back to check average SoW per cluster
cluster_profile = customer_data2.groupby('Cluster').agg(
    Avg_SoW=('SoW', 'mean'),
    Avg_Age=('Age', 'mean'),
    Avg_Sales=('Sales', 'mean'),
    Avg_APR=('Credit_Card_APR', 'mean'),
    Avg_Utilization=('Credit_Utilization', 'mean'),
    Avg_Sale_ABC_Card=('Sales_ABC_Card','mean'),
    Customer_Count=('Cluster', 'count')
).reset_index()

print(cluster_profile)


pca = PCA(n_components=2)

X_pca = pca.fit_transform(X)

cluster_labels = {
    0: 'Cluster 1',
    1: 'Cluster 2'
}

plot_labels = customer_data3['Cluster'].map(cluster_labels)

plt.figure(figsize=(10, 7))

for cluster in range(2):
    mask = customer_data3['Cluster'] == cluster
    
    plt.scatter(
        X_pca[mask, 0],
        X_pca[mask, 1],
        s=50,
        alpha=0.7,
        label=cluster_labels[cluster]
    )

plt.xlabel('Principal Component 1')
plt.ylabel('Principal Component 2')
plt.title('Customer Segmentation based on K-Means')
plt.legend()
plt.grid(True, alpha=0.3)

plt.show()

cluster_sow_spread = customer_data3.groupby('Cluster')['SoW'].agg(['mean', 'std', 'min', 'max'])
print(cluster_sow_spread)
    

##################################################
## DBSCAN
##################################################

neighbors = NearestNeighbors(n_neighbors=5)  # 5 is a common starting point for min_samples
neighbors_fit = neighbors.fit(X)
distances, indices = neighbors_fit.kneighbors(X)

# Sort distances and plot
distances = sorted(distances[:, 4])  # 4 because index starts at 0, 5th neighbor
plt.plot(distances)
plt.xlabel('Points sorted by distance')
plt.ylabel('5th Nearest Neighbor Distance')
plt.title('K-Distance Graph (look for the elbow/knee point)')
plt.show()

# Step 3: Pick eps value from the graph (where the curve bends sharply)
eps_value = 1.5  # replace this with the value you see at the bend in the graph

# Step 4: Run DBSCAN
dbscan = DBSCAN(eps=eps_value, min_samples=5)
customer_data3['DBSCAN Cluster'] = dbscan.fit_predict(X)

# Note: Cluster label -1 means "noise" / outlier, not part of any cluster

# Step 5: Check how many clusters and how many outliers were found
print(customer_data3['DBSCAN Cluster'].value_counts())


pca = PCA(n_components=2)

X_pca = pca.fit_transform(X)

plt.figure(figsize=(10, 7))

clusters = sorted(customer_data3['DBSCAN Cluster'].unique())

for cluster in clusters:

    mask = customer_data3['DBSCAN Cluster'] == cluster

    if cluster == -1:
        # Noise
        plt.scatter(
            X_pca[mask, 0],
            X_pca[mask, 1],
            c='black',
            marker='x',
            s=50,
            alpha=0.7,
            label='Noise'
        )
    else:
        plt.scatter(
            X_pca[mask, 0],
            X_pca[mask, 1],
            s=50,
            alpha=0.7,
            label=f'DBSCAN Cluster {cluster}'
        )

plt.xlabel('Principal Component 1')
plt.ylabel('Principal Component 2')
plt.title('DBSCAN Customer Clusters')
plt.legend()
plt.grid(True, alpha=0.3)

plt.show()



#################################################
############## OBJECTIVE 2 ######################
#################################################

customer_data2['Low_SoW_Flag'] = (customer_data2['SoW'] <= customer_data2['SoW'].quantile(0.33)).astype(int)


##################################################
## Logistic Regression
##################################################

from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score



# Step 1: Define Independent Variables and Target Variable

X = customer_data2[
    [
        'Age',
        'Gender_Male',
        'Membership_Type_Prime',
        'Credit_Card_Limit',
        'Credit_Card_APR',
        'Number_of_Transactions',
        'CX_Days',
        'R_Score',
        'F_Score',
        'M_Score'
    ]
]

y = customer_data2['Low_SoW_Flag']


# Step 2: Split into Train (70%) and Temp (30%)

X_train, X_temp, y_train, y_temp = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)


# Step 3: Split Temp into Validation (15%) and Test (15%)

X_val, X_test, y_val, y_test = train_test_split(
    X_temp,
    y_temp,
    test_size=0.50,
    random_state=42,
    stratify=y_temp
)


# Step 4: Standardization

scaler = StandardScaler()

numerical_columns = [
    'Age',
    'Credit_Card_Limit',
    'Credit_Card_APR',
    'Number_of_Transactions',
    'CX_Days',
]


X_train = X_train.copy()
X_val = X_val.copy()
X_test = X_test.copy()


# Fit scaler only on Training Data

X_train[numerical_columns] = scaler.fit_transform(
    X_train[numerical_columns]
)


# Transform Validation Data

X_val[numerical_columns] = scaler.transform(
    X_val[numerical_columns]
)


# Transform Test Data

X_test[numerical_columns] = scaler.transform(
    X_test[numerical_columns]
)


# Step 5: Train Logistic Regression Model

model = LogisticRegression(
    random_state=42,
    max_iter=1000
)

model.fit(X_train, y_train)


# Step 6: Validation Evaluation

y_val_pred = model.predict(X_val)
y_val_prob = model.predict_proba(X_val)[:, 1]


print("VALIDATION RESULTS")

print("Validation Accuracy:",
      accuracy_score(y_val, y_val_pred))

print("Validation ROC-AUC:",
      roc_auc_score(y_val, y_val_prob))

print("\nConfusion Matrix:")
print(confusion_matrix(y_val, y_val_pred))

print("\nClassification Report:")
print(classification_report(y_val, y_val_pred))
# As per our business problem the model was correctly able to identity 57%(Recall) of the customers that has low SoW Score 
# The accuracy for our model came to as 77.83 %

# Step 7: Test Evaluation

y_test_pred = model.predict(X_test)
y_test_prob = model.predict_proba(X_test)[:, 1]


print("\nTEST RESULTS")

print("Test Accuracy:",
      accuracy_score(y_test, y_test_pred))

print("Test ROC-AUC:",
      roc_auc_score(y_test, y_test_prob))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_test_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_test_pred))

# As per our business problem the model was correctly able to identity 56%(Recall) of the customers that has low SoW Score 
# The accuracy for our model came to as 77.81 %

########################################################
# Decision Tree
########################################################

########################################################
# Decision Tree
########################################################

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report,
    roc_auc_score
)
import pandas as pd


# Input and Target Variables

X = customer_data2[
    [
        'Age',
        'Gender_Male',
        'Membership_Type_Prime',
        'Credit_Card_Limit',
        'Credit_Card_APR',
        'Number_of_Transactions',   
        'CX_Days',
        'R_Score',
        'F_Score',
        'M_Score'
    ]
]

y = customer_data2['Low_SoW_Flag']


# Train (70%) and Temp (30%) Split

X_train, X_temp, y_train, y_temp = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)


# Validation (15%) and Test (15%) Split

X_val, X_test, y_val, y_test = train_test_split(
    X_temp,
    y_temp,
    test_size=0.50,
    random_state=42,
    stratify=y_temp
)


# Training the Decision Tree

model = DecisionTreeClassifier(
    max_depth=12,
    random_state=42
)

model.fit(X_train, y_train)


# Validation Prediction

y_val_pred = model.predict(X_val)
y_val_prob = model.predict_proba(X_val)[:, 1]


print("VALIDATION RESULTS")

print("Validation Accuracy:",
      accuracy_score(y_val, y_val_pred))

print("Validation ROC-AUC:",
      roc_auc_score(y_val, y_val_prob))

print("\nConfusion Matrix:")
print(confusion_matrix(y_val, y_val_pred))

print("\nClassification Report:")
print(classification_report(y_val, y_val_pred))


# Test Prediction

y_test_pred = model.predict(X_test)
y_test_prob = model.predict_proba(X_test)[:, 1]


print("\nTEST RESULTS")

print("Test Accuracy:",
      accuracy_score(y_test, y_test_pred))

print("Test ROC-AUC:",
      roc_auc_score(y_test, y_test_prob))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_test_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_test_pred))


# Feature Importance

feature_importance = pd.DataFrame({
    'Feature': X.columns,
    'Importance': model.feature_importances_
}).sort_values(
    by='Importance',
    ascending=False
)

print("\nFEATURE IMPORTANCE")

print(feature_importance)

#################################################
############## OBJECTIVE 3 ######################
#################################################

# Total Customer
customer_data['Customer_ID'].count()
# 45000

# Active and Non-Active Customers
customer_data.groupby(['Cx_Active','Membership_Type']).size()

#
merged = transaction_data.merge(
    customer_data[['Customer_ID', 'Cx_Active', 'Membership_Type']],
    on='Customer_ID',
    how='left'
)
result = merged.groupby(
    ['Cx_Active', 'Membership_Type', 'Category']
)['Customer_ID'].nunique().reset_index(name='Customer_Count')

print(result)

customer_data[
    customer_data['R_Score'] > 5
].groupby(  
    ['Cx_Active', 'Membership_Type']
)['Customer_ID'].count()

    
    
    
    
    
# Customers who have purchased from Grocery or Electronics
grocery_electronics_customers = transaction_data[
    (transaction_data['Transaction_Type'] == 'Sale') &
    (transaction_data['Category'].isin(['Grocery', 'Electronics']))
]['Customer_ID']


# Inactive customers with a card who purchased from Grocery or Electronics
inactive_card_customers = customer_data2[
    (customer_data2['Cx_Active'] == 0) &
    (customer_data2['Active_Card'] == 1) &
    (customer_data2['Has_Credit_Card'] == 1) &
    (customer_data2['Membership_Type_Prime'] == 0) &
    (customer_data2['Low_SoW_Flag'] == 1)
]

inactive_card_customers['Customer_ID'].count()
