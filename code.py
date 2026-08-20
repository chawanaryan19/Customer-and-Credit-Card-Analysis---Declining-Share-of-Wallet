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

customer_data.duplicated().sum()
# There are no duplicate column in th customer table

transaction_data.duplicated().sum()
# Therea are no duplicated column in the transaction table

customer_data.isna().sum()

customer_data.loc[
    customer_data['Avg_Transaction_Value'].isna(),
    ['Sales', 'Number_of_Transactions', 'Avg_Transaction_Value']
]
# There are 11 customer who has not at all bought from XYZ inc but has the active card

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

customer_data['Sales'].isna().sum()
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

########################################
# Exploratory Data Analysis
########################################

customer_data['Recent_Transaction_Date'].min()   # Timestamp('2024-08-01 00:00:00')
customer_data['Recent_Transaction_Date'].max()   # Timestamp('2026-07-31 00:00:00')
# The Transaction is of 2 year from 1/08/2024 to 31/07/2026


customer_data['Sales'].sum()
# There is a net sale of 1222651282.0. This is without subtracting return
# If we subtract return some values are coming to be negative. AS there are no sale transaction data for the returned category 

# Customers who do not have the credit card
customer_data['Credit_Card_Open_Date'].isna().sum()
# There are 6836 customers who do not have ABC credit card.

# Customer who has closed the credit card
(customer_data['Credit_Card_Closed_Date'].notna() & customer_data['Credit_Card_Open_Date'].notna()).sum()
# There are 7664 customers who has closed their ABC credit card

# Customers using cards period in days
customer_data['CX_Days'] = np.where(
    customer_data['Credit_Card_Closed_Date'].notna(),
    (customer_data['Credit_Card_Closed_Date'] - customer_data['Credit_Card_Open_Date']).dt.days,
    (pd.Timestamp('2026-07-31') - customer_data['Credit_Card_Open_Date']).dt.days
)
customer_data['CX_Days'] = customer_data['CX_Days'].fillna(0)


# Customer who has ABC co-branded Credit Card
customer_data['Has_Credit_Card'] = (customer_data['Credit_Card_Closed_Date'].isna() & customer_data['Credit_Card_Open_Date'].notna()).astype(int)                                
customer_data['Has_Credit_Card'].value_counts()
# 1    30500
# 0    14500
# There are 14500 customers who do not have ABC card. Out of which 7664 has closed the card

customer_data['Active'] = (customer_data['Recent_Transaction_Date'] <  pd.Timestamp('2026-07-31') - pd.DateOffset(months=12))
customer_data['Active'].value_counts() 
# Thee are 22334 customer who has not bought from last 1 year

(customer_data['Credit_Card_Closed_Date'].isna() & customer_data['Credit_Card_Open_Date'].isna()).sum()
# There are 6836 who do not have the credit card but is customer at XYZ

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

# 2. Plot of Net Sales by Payemnt Methods
payment_sales = (
    transaction_data
    .groupby('Payment Method')['Net_Amount']
    .sum()
    .sort_values(ascending=False)
)

ax = payment_sales.plot(kind='bar', figsize=(10, 6))

for container in ax.containers:
    ax.bar_label(container, fmt='%.0f', padding=3)


plt.title('Net Sales by Payment Method')
plt.xlabel('Payment_Method')
plt.ylabel('Sales')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()



# 3.Category wise Net Sales 
transaction_data['Net_Amount'] = transaction_data['Transaction_Amount'].where(
    transaction_data['Transaction_Type'] == 'Sale',
    -transaction_data['Transaction_Amount']
)

category_sales = (
    transaction_data
    .groupby('Category')['Net_Amount']
    .sum()
    .sort_values(ascending=False)
)

ax = category_sales.plot(kind='bar', figsize=(10, 6))

# Add labels manually
for i, value in enumerate(category_sales):
    ax.text(i, value, f'{value:,.0f}', 
            ha='center', va='bottom')

plt.title('Net Sales by Category')
plt.xlabel('Category')
plt.ylabel('Sales')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()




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
# [  7.,  16.,  27.,  39.,  54.,  72.,  97., 134., 201., 703.]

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
    customer_data['Sales'].dropna(),
    np.arange(10, 101, 10)
)
# array([  8989.747,  13297.02 ,  17017.991,  20569.214,  24324.31 ,  28276.362,  33072.679,  39161.154,  48903.146, 134375.03 ])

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
## K-Mean Clustering
#####################################################

# Dataset containing only Active Customers
customer_data2 = customer_data[
    customer_data['Active'] == 1
].copy()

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

customer_data2['Sales_ABC_Card'] = (
    customer_data2['Customer_ID']
    .map(sales)
    .fillna(0)
)

customer_data2['SoW'] = customer_data2['Sales_ABC_Card'] / customer_data2['Sales']

# Customer Cerdit Card Usage in Percentage
customer_data2['Credit_Utilization'] = (
    customer_data2['Sales_ABC_Card'] /
    customer_data2['Credit_Card_Limit']
) 
customer_data2['Credit_Utilization'] = customer_data2['Credit_Utilization']

customer_data2['Credit_Usage_Category'] = pd.cut(
    customer_data2['Credit_Utilization'],
    bins=[-float('inf'), 30, 70, float('inf')],
    labels=['Low Usage', 'Medium Usage', 'High Usage']
)

customer_data2['Credit_Usage_Category'] = pd.qcut(
    customer_data2['Credit_Utilization'],
    q=3,
    labels=['Low Usage', 'Medium Usage', 'High Usage'],
)
customer_data2['Credit_Usage_Category'].value_counts()
customer_data2['Credit_Usage_Category'].isna().sum()

customer_data2.isna().sum()

# APR Category
customer_data2['APR_Category'] = pd.qcut(
    customer_data2['Credit_Card_APR'],
    q=3,
    labels=['Low APR', 'Medium APR', 'High APR'],
    duplicates='drop'
)
customer_data2['APR_Category'].value_counts()

customer_data2.isna().sum()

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
        'Sales',
        'Number_of_Transactions',
        'CX_Days',
        'R_Score',
        'F_Score',
        'M_Score',
        'Credit_Utilization',
        'Sales_ABC_Card',
        'SoW'
    ]
].copy()

# Standardization of Variables

columns_to_standardize = [
    'Age',
    'Credit_Card_Limit',
    'Credit_Card_APR',
    'Sales',
    'Number_of_Transactions',
    'CX_Days',
    'R_Score',
    'F_Score',
    'M_Score',
    'Credit_Utilization',
    'Sales_ABC_Card'
]

scaler = StandardScaler()

customer_data3[columns_to_standardize] = scaler.fit_transform(
    customer_data3[columns_to_standardize]
)


# K-mean Clustering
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
        'Sales_ABC_Card'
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
'''
# Silhouette_Score

for k in range(2, 11):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = km.fit_predict(X)
    score = silhouette_score(X, labels)
    print(f"Clusters: {k}, Silhouette Score: {score:.3f}")
# Checked with Elbow - from graph it looks like k value is 4 but conformed with Silhouette Score it is giving as it is better for 2 
'''
# For k = 2
k = 3  # change this based on elbow graph result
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


##################################################
## Logistic Regression
##################################################

# For this objective considering customer_data 2 which has only active customers

customer_data2['Low_SoW_Flag'] = (customer_data2['SoW'] <= customer_data2['SoW'].quantile(0.33)).astype(int)


X = customer_data3[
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
        'M_Score',
        ]
] 
y = customer_data2['Low_SoW_Flag']

# Splitting the data into Train (70%) and Temp (30%)
X_train, X_temp, y_train, y_temp = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)


#  Split Temp into Validation (15%) and Test (15%)
X_val, X_test, y_val, y_test = train_test_split(X_temp, y_temp, test_size=0.5, random_state=42, stratify=y_temp)


model = LogisticRegression()
model.fit(X_train, y_train)

y_val_pred = model.predict(X_val)

print("Validation Accuracy:", accuracy_score(y_val, y_val_pred))
# Validation Accuracy: 0.7781420765027323

print(confusion_matrix(y_val, y_val_pred))
# Recall = 56 %
print(classification_report(y_val, y_val_pred))

y_test_pred = model.predict(X_test)

print("Test Accuracy:", accuracy_score(y_test, y_test_pred))
# Test Accuracy: 0.7777049180327869

print(confusion_matrix(y_test, y_test_pred))
# We will consider in this case recall which comes out to be 97%
# Recall tells us out of how many actual low SoW customers, the model correctly identified

print(model.coef_)
print(model.intercept_)




########################################################
# Decision Tree
########################################################

# Input and target Varibles
X = customer_data2[['Age','Gender_Male','Membership_Type_Prime','Credit_Card_Limit',
                    'Credit_Card_APR','Number_of_Transactions',
                    'R_Score','F_Score','M_Score',]] 
y = customer_data2['Low_SoW_Flag']

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Training the Decision Tree

model = DecisionTreeClassifier(max_depth=9, random_state=42)
model.fit(X_train, y_train)



y_pred = model.predict(X_test)

print(accuracy_score(y_test, y_pred))
# 0.6724590163934426
print(confusion_matrix(y_test, y_pred))
# Recall = 51.8%
print(classification_report(y_test, y_pred))


feature_importance = pd.DataFrame({
    'Feature': X.columns,
    'Importance': model.feature_importances_
}).sort_values(by='Importance', ascending=False)

print(feature_importance)

#################################################
############## OBJECTIVE 3 ######################
#################################################

# Total Customer
customer_data['Customer_ID'].count()
# 45000

# Active and Non-Active Customers
customer_data.groupby(['Active','Membership_Type']).size()

#
merged = transaction_data.merge(
    customer_data[['Customer_ID', 'Active', 'Membership_Type']],
    on='Customer_ID',
    how='left'
)
result = merged.groupby(
    ['Active', 'Membership_Type', 'Category']
)['Customer_ID'].nunique().reset_index(name='Customer_Count')

print(result)

customer_data[
    customer_data['R_Score'] > 5
].groupby(  
    ['Active', 'Membership_Type']
)['Customer_ID'].count()


customer_data2.to_csv("C:\\Users\\Aryan Chawan\\Desktop\\Synchrony Analytics Hackathon Case Study - NMIMS Mumbai\\Final_Customer_Data.csv")
