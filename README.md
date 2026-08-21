# Customer-and-Credit-Card-Analysis---Declining-Share-of-Wallet
Customer segmentation and predictive modelling to identify and win back declining Share of Wallet on a co-branded credit card.

# Description
A customer analytics project built for the Synchrony Analytics Hackathon 2026, tackling a declining Share of Wallet (SoW) problem for a co-branded credit card.

The project analyzes two years of transaction data to answer three questions: which customers are shifting their spend away from the card, what separates them from loyal customers, and which offers would win that spend back.

What's there in my project:

1) Customer segmentation using RFM (Recency, Frequency, Monetary) analysis, with K-Means and DBSCAN clustering explored as alternatives
2) A classification model (Logistic Regression and Decision Tree) to flag customers with low Share of Wallet
3) A targeted strategy of 11 segment-specific offers, mapped to each customer group based on their behavior

# Dataset Description
The data covers two fiscal years of transactions (Aug 2024 – Jul 2026) for XYZ Inc., linked to whether each purchase was made on the ABC co-branded credit card or another payment method. It comes as four related tables:

### 1. Customer Data (~45,000 customers)
Demographic and card-level details per customer — age, gender, Prime/Non-Prime membership, when their ABC card was opened and closed (if at all), credit limit, APR, and rolled-up spend figures like total sales, returns, and number of transactions.

### 2. Transaction Data
The dataset contains several transactions made by the customers between 2 years(Aug 2024 - Jul 2026). I has the data like how a customer has done his transaction, how much amount he has spent, how much transaction a customer has made for a particular category, transaction type - if a customer has bought it or returned it. It is a important dataset alongside with Customer Data.

### 3. Category Code
A lookup table mapping each Category_Code to a readable category name (Grocery, Electronics, Apparel, Travel, and so on).

### 4. Payment Code
A lookup table mapping each Payment_Code to a payment method (ABC Bank Credit Card, Other Bank Credit Card, Cash,UPI, XYZ Wallet).

## Structure

The project uses four interconnected datasets containing customer information, transaction-level data, category mappings, and payment-method mappings.

| Table | Rows (Approx.) | Key Columns |
|---|---:|---|
| **Customer Data** | 45,000 | `Customer_ID`, `Age`, `Membership_Type`, `Credit_Card_Open_Date`, `Credit_Card_Closed_Date`, `Credit_Card_Limit` |
| **Transaction Data** | Multiple per customer | `Customer_ID`, `Transaction_Date`, `Category_Code`, `Payment_Code`, `Transaction_Type`, `Transaction_Amount` |
| **Category Code** | 10 categories | `Category_Code`, `Category_Name` |
| **Payment Code** | 5 methods | `Payment_Code`, `Payment_Method` |


# Exploratory Data Analysis & Data Preparation

The initial stage of the analysis focused on understanding the structure and quality of the customer and transaction datasets, validating the data, and creating customer-level features required for further segmentation and Share of Wallet (SoW) analysis.

### 1. Data Quality and Duplicate Checks

The first step was to check for duplicate records in both the customer and transaction datasets. No duplicate rows were identified in either dataset. In addition, Customer_ID was checked for uniqueness in the customer table and Transaction_ID was checked for uniqueness in the transaction table. Both checks confirmed that there were no duplicate customer records or duplicate transaction IDs.

Missing-value analysis was also performed on the customer dataset. A specific check was conducted for customers where Avg_Transaction_Value was missing. These customers had no recorded purchases from XYZ Inc. despite having an active ABC co-branded credit card. This identified 11 customers with an active card but no recorded purchase activity.

### 2. Integration of Supporting Dimension Tables

The transaction dataset was enriched by merging the Category Code and Payment Code datasets using their respective code fields.

The Category Code table was merged using Category_Code to obtain the corresponding shopping category, while the Payment Code table was merged using Payment_Code to obtain the corresponding payment method. The payment method field was subsequently renamed to Payment Method for easier interpretation during analysis.

This integration allowed transaction-level analysis by both shopping category and payment method, which are important for understanding customer spending behavior and Share of Wallet.

### 3. Data Type Validation

The data types of the customer and transaction datasets were examined before analysis. Credit card opening and closing dates were explicitly converted to datetime format to enable calculations involving card tenure, card activity, customer recency, and active-card periods.

# Variables / Features Created

The following customer-level variables were created during data preprocessing and feature engineering. These variables were derived from the customer and transaction data and were subsequently used for customer profiling, RFM segmentation, activity analysis, and Share of Wallet analysis.

| Variable | Representation |
|---|---|
| `Sales` | Total value of Sale transactions made by the customer |
| `Returns` | Total value of Return transactions associated with the customer |
| `Number_of_Transactions` | Total number of Sale transactions made by the customer |
| `Recent_Transaction_Date` | Date of the customer's most recent transaction |
| `Avg_Transaction_Value` | Average value spent per Sale transaction by the customer |
| `CX_Days` | Number of days the customer held the ABC co-branded credit card during the analysis period |
| `Cx_Active` | Indicates whether the customer was active based on the one-year transaction recency criterion |
| `Active_Card` | Indicates whether the customer's ABC co-branded credit card is currently open |
| `Has_Credit_Card` | Indicates whether the customer has a recorded ABC co-branded credit card opening date |

Since the transaction dataset covers the period up to 31 July 2026, card tenure was calculated only within the analysis period. Customers whose card opening date occurred after 31 July 2026 were assigned 0 CX_Days, while card closure dates beyond the analysis period were capped at 31 July 2026.

# Key Findings from the Created Variables
The derived variables were then used to understand the overall customer base and cardholder population.

### Overall Sales
The total value of Sale transactions was: 1,222,651,282
This figure represents the sum of Sale transactions before subtracting Return transactions.
The return values were kept separately in the Returns variable for further analysis.

### Customers Without an ABC Card
There were: 6,836 customers with no recorded Credit_Card_Open_Date.
These customers therefore had no recorded ABC co-branded card ownership based on the available card opening information.

### Active ABC Cards
The Active_Card variable identified:
30,500 customers
with a currently open ABC co-branded credit card.

### Customers Without a Currently Active Card

There were: 14,500 customers without a currently open ABC co-branded card.

### This consists of two groups:
No recorded card opening date	6,836 ;
Previously held but closed card	7,664 ;
Total without active card	14,500

Therefore: 14,500 − 6,836 = 7,664 customers had previously held an ABC co-branded card but subsequently closed it.

### Customer Activity
Based on the one-year transaction recency criterion:

22,334 customers had not purchased from XYZ Inc. during the preceding year.
22,666 customers had made a purchase during the preceding year.

This provides an initial split of the customer base based on recent purchase activity.
