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

1. Customer Data (~45,000 customers)
Demographic and card-level details per customer — age, gender, Prime/Non-Prime membership, when their ABC card was opened and closed (if at all), credit limit, APR, and rolled-up spend figures like total sales, returns, and number of transactions.

2. Transaction Data
The dataset contains several transactions made by the customers between 2 years(Aug 2024 - Jul 2026). I has the data like how a customer has done his transaction, how much amount he has spent, how much transaction a customer has made for a particular category, transaction type - if a customer has bought it or returned it. It is a important dataset alongside with Customer Data.

4. Category Code
A lookup table mapping each Category_Code to a readable category name (Grocery, Electronics, Apparel, Travel, and so on).

5. Payment Code
A lookup table mapping each Payment_Code to a payment method (ABC Bank Credit Card, Other Bank Credit Card, Cash,UPI, XYZ Wallet).

## Structure

The project uses four interconnected datasets containing customer information, transaction-level data, category mappings, and payment-method mappings.

| Table | Rows (Approx.) | Key Columns |
|---|---:|---|
| **Customer Data** | 45,000 | `Customer_ID`, `Age`, `Membership_Type`, `Credit_Card_Open_Date`, `Credit_Card_Closed_Date`, `Credit_Card_Limit` |
| **Transaction Data** | Multiple per customer | `Customer_ID`, `Transaction_Date`, `Category_Code`, `Payment_Code`, `Transaction_Type`, `Transaction_Amount` |
| **Category Code** | 10 categories | `Category_Code`, `Category_Name` |
| **Payment Code** | 5 methods | `Payment_Code`, `Payment_Method` |
