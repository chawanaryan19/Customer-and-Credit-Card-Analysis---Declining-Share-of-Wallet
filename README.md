# Customer-and-Credit-Card-Analysis---Declining-Share-of-Wallet
Customer segmentation and predictive modelling to identify and win back declining Share of Wallet on a co-branded credit card.

---

# Description
A customer analytics project built for the Synchrony Analytics Hackathon 2026, tackling a declining Share of Wallet (SoW) problem for a co-branded credit card.

The project analyzes two years of transaction data to answer three questions: which customers are shifting their spend away from the card, what separates them from loyal customers, and which offers would win that spend back.

What's there in my project:

1) Customer segmentation using RFM (Recency, Frequency, Monetary) analysis, with K-Means and DBSCAN clustering explored as alternatives
2) A classification model (Logistic Regression and Decision Tree) to flag customers with low Share of Wallet
3) A targeted strategy of 11 segment-specific offers, mapped to each customer group based on their behavior

> **Note:** The values mentioned below may have minor differences from the values shown in the tables. **The table output should be considered the final and accurate result.**
---

# Dataset Description
The data covers two fiscal years of transactions (Aug 2024 – Jul 2026) for XYZ Inc., linked to whether each purchase was made on the ABC co-branded credit card or another payment method. It comes as four related tables:

#### 1. Customer Data (~45,000 customers)
Demographic and card-level details per customer — age, gender, Prime/Non-Prime membership, when their ABC card was opened and closed (if at all), credit limit, APR, and rolled-up spend figures like total sales, returns, and number of transactions.

#### 2. Transaction Data
The dataset contains several transactions made by the customers between 2 years(Aug 2024 - Jul 2026). I has the data like how a customer has done his transaction, how much amount he has spent, how much transaction a customer has made for a particular category, transaction type - if a customer has bought it or returned it. It is a important dataset alongside with Customer Data.

#### 3. Category Code
A lookup table mapping each Category_Code to a readable category name (Grocery, Electronics, Apparel, Travel, and so on).

#### 4. Payment Code
A lookup table mapping each Payment_Code to a payment method (ABC Bank Credit Card, Other Bank Credit Card, Cash,UPI, XYZ Wallet).

### Structure

The project uses four interconnected datasets containing customer information, transaction-level data, category mappings, and payment-method mappings.

| Table | Rows (Approx.) | Key Columns |
|---|---:|---|
| **Customer Data** | 45,000 | `Customer_ID`, `Age`, `Membership_Type`, `Credit_Card_Open_Date`, `Credit_Card_Closed_Date`, `Credit_Card_Limit` |
| **Transaction Data** | Multiple per customer | `Customer_ID`, `Transaction_Date`, `Category_Code`, `Payment_Code`, `Transaction_Type`, `Transaction_Amount` |
| **Category Code** | 10 categories | `Category_Code`, `Category_Name` |
| **Payment Code** | 5 methods | `Payment_Code`, `Payment_Method` |

---

# Exploratory Data Analysis & Data Preparation

The initial stage of the analysis focused on understanding the structure and quality of the customer and transaction datasets, validating the data, and creating customer-level features required for further segmentation and Share of Wallet (SoW) analysis.

#### 1. Data Quality and Duplicate Checks

The first step was to check for duplicate records in both the customer and transaction datasets. No duplicate rows were identified in either dataset. In addition, Customer_ID was checked for uniqueness in the customer table and Transaction_ID was checked for uniqueness in the transaction table. Both checks confirmed that there were no duplicate customer records or duplicate transaction IDs.

Missing-value analysis was also performed on the customer dataset. A specific check was conducted for customers where Avg_Transaction_Value was missing. These customers had no recorded purchases from XYZ Inc. despite having an active ABC co-branded credit card. This identified 11 customers with an active card but no recorded purchase activity.

#### 2. Integration of Supporting Dimension Tables

The transaction dataset was enriched by merging the Category Code and Payment Code datasets using their respective code fields.

The Category Code table was merged using Category_Code to obtain the corresponding shopping category, while the Payment Code table was merged using Payment_Code to obtain the corresponding payment method. The payment method field was subsequently renamed to Payment Method for easier interpretation during analysis.

This integration allowed transaction-level analysis by both shopping category and payment method, which are important for understanding customer spending behavior and Share of Wallet.

#### 3. Data Type Validation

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

---

# Key Findings from the Created Variables
The derived variables were then used to understand the overall customer base and cardholder population.

### Overall Sales
The total value of Sale transactions was: 1,222,651,282
This figure represents the sum of Sale transactions before subtracting Return transactions.
The return values were kept separately in the Returns variable for further analysis.

### Customer Segmentation by Customer Status
The image below shows the customer segmentation based on Active Status, Card Status, and Membership Type, providing an overview of the customer base across these key dimensions.

<img width="1983" height="793" alt="image" src="https://github.com/user-attachments/assets/9aa18341-285c-4882-90e0-ab84798e672e" />

### Gender and Membership Analysis
The graph below illustrates the distribution of customers by Gender and Membership Type, highlighting which gender segment has a stronger inclination toward the membership program.

<img width="803" height="563" alt="image" src="https://github.com/user-attachments/assets/9f389c4b-7f78-464f-a6e4-7c1d137d13af" />

### Transaction Analysis by Payment Method
The image below presents the total transaction value across different payment methods, providing insights into the preferred modes of payment used by customers.

<img width="1425" height="849" alt="image" src="https://github.com/user-attachments/assets/456a69c7-a059-4f5d-8dde-e2595314827a" />

### Category-wise Sales Analysis
The image below showcases the category-wise sales generated by XYZ Inc., highlighting the product categories that contribute most significantly to overall sales.

<img width="1424" height="849" alt="image" src="https://github.com/user-attachments/assets/8807252b-4f3d-4400-9c74-11f2dc4e629e" />

### Customers Holding Cards but Not Purchasing from XYZ Inc.
During the exploratory analysis, I identified a group of customers who hold cards but have not made any purchases from XYZ Inc. This segment represents a potential opportunity for customer acquisition and increased card usage. Interestingly, some of these customers also hold Prime Membership, indicating an opportunity to understand the reasons behind their lack of purchases and develop targeted strategies to encourage engagement and transactions with XYZ Inc.

<img width="1521" height="408" alt="image" src="https://github.com/user-attachments/assets/a84efd60-1446-4887-ab1d-1ff756b95354" />

---

# Business Objective 1: Customer Segmentation

# RFM Customer Segmentation
To understand customer purchasing behavior and identify actionable customer segments, **RFM (Recency, Frequency, Monetary) analysis** was performed. Each customer was evaluated based on how recently they purchased, how frequently they transacted, and the monetary value of their transactions.

### 1. Recency

**Recency** measures the number of days since a customer's most recent transaction. The reference date used for the analysis was **31 July 2026**.

A lower Recency value indicates that the customer purchased more recently, and therefore receives a higher R-score.

```python
customer_data['Recency'] = (
    pd.Timestamp('2026-07-31') - customer_data['Recent_Transaction_Date']
).dt.days
```

The Recency distribution was divided into **10 percentile-based groups** using `pd.qcut()`. Customers in the most recent group received an **R-score of 10**, while customers with the longest time since their last transaction received an **R-score of 1**.

```python
customer_data['R_Score'] = pd.qcut(
    customer_data['Recency'],
    q=10,
    labels=range(10, 0, -1)
)
```

### 2. Frequency

**Frequency** represents the number of transactions made by each customer. Customers with a higher number of transactions are considered more frequent buyers.

The transaction frequency was divided into **10 percentile-based groups** and assigned scores from **0 to 9**, where a higher score represents a higher transaction frequency.

```python
customer_data['F_Score'] = pd.qcut(
    customer_data['Number_of_Transactions'],
    q=10,
    labels=range(0, 10, 1)
)
```

### 3. Monetary

**Monetary value** represents the customer's total transaction value. The monetary distribution was also divided into **10 percentile-based groups**.

Customers in higher monetary-value groups receive a higher M-score.

```python
customer_data['M_Score'] = pd.qcut(
    customer_data['Sales'],
    q=10,
    labels=range(0, 10, 1)
)
```

### 4. RFM Score

The three individual scores were combined to create an overall **RFM Score**.

```python
customer_data['RFM Score'] = (
    customer_data['R_Score'].astype('str') +
    customer_data['F_Score'].astype('str') +
    customer_data['M_Score'].astype('str')
)
```

For example:

| R-Score | F-Score | M-Score | RFM Score |
| ------: | ------: | ------: | --------- |
|       4 |       6 |       6 | 466       |
|       1 |       4 |       2 | 142       |
|       8 |       8 |       9 | 889       |

A higher score generally indicates a customer who has purchased more recently, purchases more frequently, and generates greater monetary value.

### 5. Customer Segmentation

Customers were assigned to segments using a rule-based approach based on their individual R, F, and M scores.

| Segment                   | Customer Characteristics                                                                             |
| ------------------------- | ---------------------------------------------------------------------------------------------------- |
| **Champions**             | Highly recent, frequent, and high-value customers                                                    |
| **Loyal High-Value**      | Frequent customers generating high monetary value                                                    |
| **Big Spenders**          | High monetary-value customers with strong frequency and recency                                      |
| **Frequent Buyers**       | Recent customers with high purchasing frequency and monetary value                                   |
| **Promising Customers**   | Recent customers with an overall moderate-to-high RFM profile                                        |
| **Occasional Buyers**     | Less recent but relatively frequent and high-value customers                                         |
| **Potential Loyalists**   | Recent customers with lower frequency and monetary value who could be developed into loyal customers |
| **At-Risk Loyals**        | Less recent customers who previously demonstrated reasonable frequency and monetary value            |
| **Hibernating Customers** | Inactive customers with relatively low frequency but some historical monetary value                  |
| **Lost Customers**        | Customers with low recency, frequency, and monetary scores                                           |
| **Regular Customers**     | Customers with a moderate overall RFM profile                                                        |
| **Needs Attention**       | Customers who do not satisfy the criteria for the other defined segments                             |

The segmentation was implemented using a **rule-based classification approach**:

```python
def rfm_segment(row):
    r, f, m = row['R_Score'], row['F_Score'], row['M_Score']
    avg_score = (r + f + m) / 3

    if r >= 8 and f >= 8 and m >= 8:
        return 'Champions'
    elif f >= 8 and m >= 8:
        return 'Loyal High-Value'
    elif m >= 8 and f >= 6 and r > 6:
        return 'Big Spenders'
    elif r >= 8 and f >= 6 and m > 6:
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

customer_data['RFM Segment'] = customer_data.apply(
    rfm_segment,
    axis=1
)
```

### 6. RFM Segment Distribution
The number of customers in each segment was then calculated to understand the composition of the customer base.

```python
customer_data['RFM Segment'].value_counts()
```

| RFM Segment           | Number of Customers |
| --------------------- | ------------------: |
| Potential Loyalists   |               8,208 |
| Promising Customers   |               7,272 |
| Needs Attention       |               6,504 |
| Loyal High-Value      |               4,379 |
| Lost Customers        |               3,641 |
| At-Risk Loyals        |               3,596 |
| Occasional Buyers     |               3,428 |
| Regular Customers     |               2,613 |
| Champions             |               1,889 |
| Hibernating Customers |               1,685 |
| Frequent Buyers       |                 911 |
| Big Spenders          |                 874 |
| **Total**             |          **45,000** |

This segmentation provides a foundation for developing **targeted marketing strategies**. For example, Champions can be targeted for retention and loyalty initiatives, At-Risk Loyals can be targeted with re-engagement campaigns, and Potential Loyalists can be encouraged to increase their purchase frequency.

### RFM Segmentation Framework
The overall methodology can be summarized as:

**Transaction Data → Recency, Frequency & Monetary Metrics → Percentile-Based Scoring → RFM Score → Rule-Based Customer Segments → Targeted Marketing Actions**

## Additional Segmentation Analysis

As part of the exploratory analysis, **K-Means and DBSCAN clustering techniques** were also applied to identify customer segments based on their behavioral characteristics.

However, the resulting clusters did not provide sufficiently clear or interpretable customer groups for the final analysis. Therefore, these clustering results were not included in the main report, and the **RFM-based rule-driven segmentation** was used as the primary segmentation approach.

The implementation and detailed code for the K-Means and DBSCAN approaches are available separately in the project code file for reference.

> **Note:** K-Means and DBSCAN were explored as alternative segmentation techniques, but were excluded from the final segmentation framework because the resulting clusters were not sufficiently distinct or business-interpretable.

---

# Business Objective 2: Identification of Low Share of Wallet Customers

### Objective

Share of Wallet (SoW) represents the proportion of a customer's relevant spending that is made through the bank's credit card. Customers with a low SoW represent a potential opportunity because they are using the bank's card for only a relatively small portion of their spending.

The objective of this model is therefore to determine whether a customer is likely to belong to the Low SoW group based on their existing demographic, customer, credit-card, transaction, and RFM characteristics.

The target variable used for the model is:
- **Low_SoW_Flag = 1** → Customer has Low SoW means they have **SoW < 30%**
- **Low_SoW_Flag = 0** → Customer does not have Low SoW mean they have **SoW >= 30%**

The percent of SoW can be changed according to the business requirement 

The analysis was conducted only on active customers, as inactive customers are not relevant to the objective of identifying opportunities to increase current credit-card usage.

# Modeling Approach

## Logestic Regression

A Logistic Regression model was used because the dependent variable is binary. The model estimates the probability that a customer belongs to the Low SoW category.

The model uses the following customer characteristics:

| Variable               | Business Interpretation                               |
| ---------------------- | ----------------------------------------------------- |
| Age                    | Customer demographic characteristic                   |
| Gender                 | Customer demographic characteristic                   |
| Membership Type        | Indicates whether the customer is Prime or Non-Prime  |
| Credit Card Limit      | Indicates the customer's available credit capacity    |
| Credit Card APR        | Represents the cost associated with credit-card usage |
| Number of Transactions | Measures overall transaction activity                 |
| CX Days                | Represents customer tenure/relationship duration      |
| R Score                | Measures transaction recency                          |
| F Score                | Measures transaction frequency                        |
| M Score                | Measures monetary value of transactions               |


The variables SoW, Sales_ABC_Card, and other variables directly derived from the target were not included as predictors. This prevents target leakage, where information directly used to determine the target is provided to the model.


### Data Preparation

The dataset was divided into three independent subsets:
| Dataset    | Proportion | Purpose                                                  |
| ---------- | ---------: | -------------------------------------------------------- |
| Training   |        70% | Model estimation                                         |
| Validation |        15% | Model evaluation and potential model/threshold decisions |
| Test       |        15% | Final unbiased evaluation                                |

Stratified sampling was used during the splitting process to maintain a similar proportion of Low SoW and Non-Low SoW customers across the three datasets.

The numerical variables were standardized using StandardScaler. Importantly, the scaler was fitted only on the training data and subsequently used to transform the validation and test data. This prevents information from the validation or test datasets from influencing the training process.

The binary dummy variables for Gender and Membership Type were retained in their original 0/1 form and were not standardized.

### Model Evaluation

Because the primary business requirement is to identify customers with Low SoW, accuracy alone is not sufficient for evaluating the model.
The most important metric is therefore Recall for the Low SoW class.
Recall answers the following business question:
**Of all the customers who actually have Low SoW, what proportion were successfully identified by the model?**

This is particularly important because failing to identify a genuine Low SoW customer represents a potential missed opportunity for the bank.

Other evaluation metrics were also considered:

Precision — Of the customers predicted as Low SoW, how many actually have Low SoW?
F1-score — Provides a balance between Precision and Recall.
Accuracy — Measures the overall proportion of correctly classified customers.
ROC-AUC — Measures the model's ability to distinguish between Low SoW and Non-Low SoW customers across different classification thresholds.


### Validation Results

The Logistic Regression model produced the following validation results:

| Metric              |     Result |
| ------------------- | ---------: |
| Accuracy            | **77.98%** |
| ROC-AUC             | **80.02%** |
| Precision — Low SoW |    **70%** |
| Recall — Low SoW    |    **58%** |
| F1-score — Low SoW  |    **64%** |

### Validation Confusion Matrix

|                         | Predicted: Not Low SoW | Predicted: Low SoW |
| ----------------------- | ---------------------: | -----------------: |
| **Actual: Not Low SoW** |                  2,689 |                376 |
| **Actual: Low SoW**     |                    631 |                879 |


The model correctly identified **879** out of **1,510** actual Low SoW customers, resulting in a recall of approximately **58%**.

This means that the model was able to identify more than half of the customers who actually had Low SoW.

However, **655** Low SoW customers were not identified by the model, indicating that there is still room to improve the model's ability to capture Low SoW customers.

The Low SoW precision of **70%** indicates that approximately **7 out of every 10** customers classified by the model as Low SoW were actually Low SoW customers.

### Test Results

The final model was evaluated on the previously untouched test dataset.
| Metric              |     Result |
| ------------------- | ---------: |
| Accuracy            | **78.20%** |
| ROC-AUC             | **79.34%** |
| Precision — Low SoW |    **72%** |
| Recall — Low SoW    |    **56%** |
| F1-score — Low SoW  |    **63%** |

### Test Confusion Matrix
|                         | Predicted: Not Low SoW | Predicted: Low SoW |
| ----------------------- | ---------------------: | -----------------: |
| **Actual: Not Low SoW** |                  2,732 |                334 |
| **Actual: Low SoW**     |                    663 |                846 |


The model correctly identified **838** out of **1,509** actual Low SoW customers.

Therefore, the Low SoW recall was approximately **56%**.

In business terms, this means:

The model successfully identifies approximately **56%** of customers who actually have Low SoW.

At the same time, approximately **44%** of actual Low SoW customers are not identified by the model at the default classification threshold.

### Interpretation of the Results

The model achieved a test accuracy of **77.77%**, indicating that approximately **78%** of all customers were classified correctly.

However, accuracy is not the primary measure for this business objective. The more important result is the **56%** recall for Low SoW customers.

This indicates that the model can identify a meaningful proportion of customers who have low Share of Wallet, but it does not capture all potential Low SoW customers.

The model's **71%** precision is also important. It indicates that the majority of customers flagged as Low SoW are genuinely Low SoW customers. Therefore, the model provides a reasonably targeted customer group rather than flagging a large number of customers incorrectly.

The **80.34%** ROC-AUC further indicates that the model has a reasonably good ability to distinguish between Low SoW and Non-Low SoW customers.

### Business Interpretation

From a business perspective, the model can be used as a customer identification and targeting tool.

Customers predicted as Low SoW can be passed to the marketing or customer-engagement team for further analysis and targeted interventions.

For example, the bank could investigate whether these customers are suitable for:

- Personalized credit-card offers
- Category-specific offers
- Cashback or reward incentives
- Merchant/category promotions
- Increased card engagement campaigns
- Personalized communication based on transaction behaviour

The model therefore helps move from a broad customer base toward a more focused group of customers who may represent potential SoW growth opportunities.

### Model Limitation and Next Step

The current model uses the default classification threshold of 0.50 to classify customers as Low SoW or Non-Low SoW.

Since the primary business objective is to identify Low SoW customers, recall is particularly important. A potential next step is therefore to evaluate different probability thresholds.

Lowering the classification threshold could allow the model to identify more Low SoW customers and increase recall. However, this would generally come at the cost of lower precision, meaning more customers who are not actually Low SoW may also be flagged.

Therefore, the final classification threshold should be selected based on the business's tolerance for:

**False Negatives**: Actual Low SoW customers who are not identified.
**False Positives**: Customers identified as Low SoW who do not actually have Low SoW.

This threshold analysis can help determine the most appropriate balance between customer coverage and targeting accuracy.

### Final Conclusion

The Logistic Regression model provides a reasonable first-stage predictive approach for identifying Low SoW customers.

The final test results show:

- Accuracy: 77.77%
- ROC-AUC: 80.34%
- Low SoW Precision: 71%
- Low SoW Recall: 56%
- Low SoW F1-score: 62%

Since the primary objective is to identify customers with Low SoW, Recall for the Low SoW class is the primary business metric, while Precision and F1-score provide supporting measures of targeting quality.

The model is therefore suitable as a baseline customer identification model, but threshold optimization and potentially more advanced models should be explored to improve the identification of Low SoW customers.


## Decision Tree Model

### Model Selection

A **Decision Tree Classifier** was selected as a second predictive approach for the Low SoW identification problem.

Unlike Logistic Regression, which assumes a linear relationship between the predictors and the log-odds of the target, a Decision Tree can capture:
* Non-linear relationships
* Interaction effects between variables
* Different customer behavior patterns across segments

This makes the Decision Tree useful for determining whether combinations of customer characteristics can distinguish Low SoW customers from other customers.

A maximum tree depth of **12** was used in the initial model to control the complexity of the tree and reduce the risk of excessive overfitting.


### Input Variables

The same set of predictors used for the Logistic Regression model was used for the Decision Tree to ensure a fair comparison between the two models.

| Variable               | Business Interpretation                               |
| ---------------------- | ----------------------------------------------------- |
| Age                    | Customer demographic characteristic                   |
| Gender                 | Customer demographic characteristic                   |
| Membership Type        | Indicates Prime or Non-Prime membership               |
| Credit Card Limit      | Represents available credit capacity                  |
| Credit Card APR        | Represents the cost associated with credit-card usage |
| Number of Transactions | Measures customer transaction activity                |
| CX Days                | Represents customer relationship tenure               |
| R Score                | Measures transaction recency                          |
| F Score                | Measures transaction frequency                        |
| M Score                | Measures monetary value of transactions               |

Variables directly related to the construction of the Low SoW target, such as `SoW` and `Sales_ABC_Card`, were excluded to prevent target leakage.

### Data Splitting

The dataset was divided into three subsets:

| Dataset    | Proportion | Purpose                                       |
| ---------- | ---------: | --------------------------------------------- |
| Training   |        70% | Train the Decision Tree                       |
| Validation |        15% | Evaluate model performance during development |
| Test       |        15% | Final evaluation of the model                 |

Stratified sampling was used to maintain a similar distribution of Low SoW and Non-Low SoW customers across the datasets.

The same data splitting strategy was used for the Logistic Regression model so that the two models could be compared fairly.


### Data Preprocessing

Decision Trees do **not require feature standardization** because the algorithm makes decisions based on threshold-based splits rather than distance calculations or coefficient magnitudes.

Therefore, the original numerical values were used directly.

The binary dummy variables for Gender and Membership Type were also retained in their 0/1 format.

RFM scores were kept in their original 1–10 scale.


### Model Evaluation

Since the primary objective is to identify customers with Low SoW, the evaluation focuses particularly on the performance of the **Low SoW class**.

The following metrics were considered:

* **Accuracy** — Overall proportion of correctly classified customers.
* **Precision for Low SoW** — Proportion of customers predicted as Low SoW who actually have Low SoW.
* **Recall for Low SoW** — Proportion of actual Low SoW customers successfully identified by the model.
* **F1-score for Low SoW** — Balance between Precision and Recall.
* **ROC-AUC** — Overall ability of the model to distinguish between Low SoW and Non-Low SoW customers.

Recall is particularly important because the business objective is to identify as many genuine Low SoW customers as possible.


### Results

The Decision Tree model should be evaluated on both the validation and test datasets.

| Metric            | Validation     |       Test |
| ----------------- | -------------: | ---------: |
| Accuracy          |     **75.41%** | **76.22%** |
| ROC-AUC           |     **72.23%** | **73.51%** |
| Low SoW Precision |        **66%** |    **68%** |
| Low SoW Recall    |        **51%** |    **53%** |
| Low SoW F1-score  |        **58%** |    **59%** |


### Feature Importance

One of the advantages of the Decision Tree is its ability to provide feature importance values.

| Rank | Feature                | Importance |
| ---: | ---------------------- | ---------: |
|    1 | **CX_Days**            | **61.98%** |
|    2 | Credit_Card_APR        |      8.65% |
|    3 | Credit_Card_Limit      |      7.22% |
|    4 | Age                    |      5.28% |
|    5 | F_Score                |      5.06% |
|    6 | Number_of_Transactions |      4.80% |
|    7 | R_Score                |      3.38% |
|    8 | M_Score                |      1.99% |
|    9 | Gender_Male            |      0.82% |
|   10 | Membership_Type_Prime  |      0.81% |

* CX_Days was the most influential predictive feature in the Decision Tree, accounting for approximately 62% of the model's total feature importance.
* Gender and Membership Type appear relatively unimportant.
* **F_Score > R_Score > M_Score** :  This suggests that transaction frequency contributes more to the Decision Tree's predictions than monetary value.

### Interpreatation

The Decision Tree achieved a test accuracy of 76.22% and ROC-AUC of 73.51%. For the primary business objective of identifying Low SoW customers, it achieved a recall of 53%, meaning that it correctly identified 53% of customers who actually had Low SoW. Its precision for the Low SoW class was 68%, indicating that the majority of customers identified as Low SoW were genuinely Low SoW customers.

However, when compared with Logistic Regression, the Decision Tree performed worse across the major evaluation metrics. Logistic Regression achieved higher accuracy (77.77%), ROC-AUC (80.34%), Low SoW precision (71%), recall (56%), and F1-score (62%). Therefore, Logistic Regression is currently the preferred model for Business Objective 2.

The Decision Tree nevertheless provides valuable interpretability through its feature importance results. CX_Days was by far the most influential predictor, accounting for approximately 61.98% of the model's feature importance, followed by Credit Card APR (8.65%) and Credit Card Limit (7.22%). This indicates that customer tenure and credit-card characteristics play an important role in the tree's classification decisions. However, these feature importance values represent predictive contribution and should not be interpreted as causal effects

### Conclusion

The Decision Tree provides a non-linear classification approach for identifying Low SoW customers and complements the Logistic Regression model developed for the same business objective.

The final model selection should not be based solely on accuracy. Since the primary objective is to identify customers who actually have Low SoW, **Recall for the Low SoW class should be treated as the primary business metric**, with Precision, F1-score, and ROC-AUC used as supporting measures.

The Decision Tree's feature importance output also provides additional business insight into which customer characteristics contribute most to the model's identification of Low SoW customers.

The final Decision Tree can therefore be evaluated alongside Logistic Regression to determine which approach provides the most useful combination of **customer identification performance, targeting accuracy, and business interpretability**.

## Comparison with Logistic Regression

The Decision Tree should be compared with the Logistic Regression model using the same test dataset and the same evaluation metrics.
| Metric            | Logistic Regression | Decision Tree | Better              |
| ----------------- | ------------------: | ------------: | ------------------- |
| Test Accuracy     |          **77.77%** |        76.22% | Logistic Regression |
| Test ROC-AUC      |          **80.34%** |        73.51% | Logistic Regression |
| Low SoW Precision |             **71%** |           68% | Logistic Regression |
| Low SoW Recall    |             **56%** |           53% | Logistic Regression |
| Low SoW F1        |             **62%** |           59% | Logistic Regression |

Because the business objective is customer identification rather than simply maximizing overall classification accuracy, **Low SoW Recall should receive the greatest consideration when selecting between the models**.

A model with slightly lower accuracy but substantially higher Low SoW recall may be more valuable from a business perspective if the cost of missing potential Low SoW customers is high.

---

# Business Objective 3: Marketing Stratergies

The following strategies are designed to increase customer engagement, purchase frequency, and Share of Wallet (SoW) for the co-branded credit card at XYZ Inc.

**1. 🎟️ Personalized Coupons**

Offer personalized discount coupons based on products and categories that customers frequently purchase. By providing discounts on products customers already prefer, the campaign can encourage repeat purchases and increase card usage.

**2. 🎁 Scratch & Win**

Send digital scratch cards directly to customers through SMS. Customers can instantly reveal surprise rewards such as discount coupons, cashback, or other offers.

This creates an element of excitement and encourages customers to make additional purchases using the co-branded credit card.

**3. 💳 Points on Every Purchase**

Reward customers with loyalty points for every purchase made using the co-branded credit card at XYZ Inc.

The accumulation of points provides customers with an additional incentive to use the card for their regular purchases, thereby increasing transaction frequency and card engagement.

**4. 🎉 Festive Season Offers**

Introduce exclusive festive-season discounts and promotional offers through digital or physical promotional pamphlets.

Customers can receive special offers on products during major festive periods, encouraging them to shift more of their seasonal spending toward the co-branded credit card.

**5. ⭐ Early Access for Prime Members**

Provide Prime members with early access to promotional offers before they become available to other customers.

This creates an additional benefit associated with Prime membership and encourages members to use their co-branded card during promotional periods.

**6. 🎁 Welcome Reward for New & Upgraded Members**

Provide a welcome reward to:

New co-branded cardholders
Customers upgrading to Prime membership

The reward could include cashback, bonus points, discount coupons, or a small promotional gift.

The objective is to create a positive first experience and encourage customers to begin using the co-branded credit card regularly.

**7. 🏆 Champion Customer Recognition**

Recognize customers classified as Champions based on their RFM characteristics and high-value engagement.

Champions can receive exclusive benefits such as:

- Special merchandise
- Exclusive coupons
- Bonus reward points
- Personalized offers
- Early access to selected promotions

This strategy aims to strengthen loyalty among the highest-value customers.

**8. 🐂 Big Bull Reward**

Introduce a Big Bull Reward for customers demonstrating high spending through the co-branded credit card.

Customers who achieve a predefined spending threshold can unlock a special reward, badge, cashback benefit, or exclusive merchandise.

This encourages high-value customers to consolidate more of their spending through the co-branded card.

**9. 📱 Personalized SMS & Email Reminders**

Send personalized SMS and email reminders to customers who purchase infrequently.

The communication can be triggered when products or categories that the customer frequently purchases are available or when relevant offers are introduced.

For example:

"The products you love are back! Get an exclusive offer when you shop using your XYZ co-branded credit card."

The objective is to bring infrequent customers back to the store and encourage them to use the co-branded card.

**10. 🎯 Chase Your Own Target**

Create personalized spending targets based on each customer's previous monetary value.

For example, if a customer's previous spending was ₹10,000, the customer could receive a personalized challenge:

"Spend ₹12,000 this month and receive ₹500 cashback."

The target should be personalized rather than being the same for every customer.

Customers who achieve their target can receive rewards such as:
- Cashback
- Bonus points
- Discount coupons
- Exclusive merchandise

This strategy encourages customers to gradually increase their spending through the co-branded credit card.

### Customer Segmentation & Reward Matrix

| **Segment**               | **Primary Objective**           | 🎟️ **Coupon** | 🎁 **Scratch & Win** | 💳 **Points** | 🎉 **Festive Offers** | 📱 **Personalized SMS / Email** | ⭐ **Early Access / Prime** | 🏆 **Champion Recognition** | 🐂 **Big Bull Reward** |
| ------------------------- | ------------------------------- | :------------: | :------------------: | :-----------: | :-------------------: | :-----------------------------: | :------------------------: | :-------------------------: | :--------------------: |
| **Champions**             | Retain & recognize              |                |                      |       ✓       |                     ✓ |                                 |              ✓             |              ✓              |            ✓           |
| **Loyal High-Value**      | Protect high-value relationship |        ✓       |                      |       ✓       |           ✓           |                                 |              ✓             |              ✓              |            ✓           |
| **Big Spenders**          | Increase SoW                    |        ✓       |                      |       ✓       |           ✓           |                                 |                ✓           |                             |            ✓           |
| **Frequent Buyers**       | Increase card usage & SoW       |        ✓       |           ✓          |       ✓       |           ✓           |                                 |                            |                             |                        |
| **Promising Customers**   | Convert into loyal customers    |        ✓       |           ✓          |       ✓       |           ✓           |                ✓                |                            |                             |                        |
| **Occasional Buyers**     | Increase purchase frequency     |        ✓       |           ✓          |       ✓       |           ✓           |                ✓                |                            |                             |                        |
| **Potential Loyalists**   | Build loyalty                   |        ✓       |           ✓          |       ✓       |                       |                ✓                |                            |                             |                        |
| **At-Risk Customers**     | Prevent churn                   |        ✓       |           ✓          |               |                       |                ✓                |                            |                             |                        |
| **Hibernating Customers** | Reactivate                      |        ✓       |           ✓          |               |                       |                ✓                |                            |                             |                        |
| **Regular Customers**     | Increase engagement & SoW       |        ✓       |                      |       ✓       |           ✓           |                ✓                |                            |                             |                        |
| **Lost Customers**        | Win back                        |        ✓       |           ✓          |               |                       |                ✓                |                            |                             |                        |
| **Needs Attention**       | Re-engage before churn          |        ✓       |           ✓          |       ✓       |                       |                ✓                |                            |                             |                        |


### SoW Based Customer Segmentation


<img width="1456" height="670" alt="image" src="https://github.com/user-attachments/assets/fe84d9f5-50f0-40f0-bc0f-1b6c665dce08" />

Beyond activity status, we further segment customers using Share of Wallet (SoW) — the proportion of a customer's total spend at XYZ Inc. that goes through the co-branded card. Customers with SoW below 30% are classified as Low SoW, meaning they are shopping at XYZ Inc. but predominantly using other payment methods instead of the co-branded card.

As shown in the segmentation chart, nearly one-third of customers in every category fall into the Low SoW bucket. This is a significant and consistent pattern across segments, indicating a large pool of customers who are already engaging with XYZ Inc. but not with our card — representing a high-value opportunity, since acquiring their spend requires a shift in payment behavior rather than acquiring a new customer altogether.

A high concentration of Low SoW customers likely points to low awareness — many of these customers may simply not know about the benefits tied to the co-branded card and Prime membership. Rather than being disengaged, they may just be uninformed. This makes awareness-driven campaigns a high-leverage lever for improving SoW.

To convert Low SoW customers into higher-value, card-first spenders, we propose a targeted awareness campaign highlighting category-wise cashback benefits:

| Category               | Cashback Benefit |
|------------------------|------------------|
| Grocery                | 5% off           |
| Electronics            | 3% off           |
| All Other Categories   | 1% off           |

**Campaign channels:**
* Pamphlets/flyers distributed at XYZ Inc. stores and touchpoints, clearly listing the cashback benefits by category.
* Outbound calling targeted at inactive Prime customers, personally walking them through the reactivation offer (as outlined in the Inactive Customer Strategy above) alongside these cashback benefits.

**Expected impact:**
- Increased awareness of card benefits among existing Low SoW customers, encouraging them to shift more of their spend to the co-branded card.
- Higher card usage across grocery, electronics, and general categories.
- New customer acquisition, as word-of-mouth and visible in-store promotion attract shoppers who are not yet part of the program.


## Re-Engagement Strategy for Inactive Customers

The objective is to re-engage inactive customers, particularly former Prime customers who previously used the co-branded credit card but are no longer active.

#### 1. Former Prime Customers

Offer **One month of Free Prime membership** to inactive Prime customers to encourage them to return and resume their purchases.

#### 2. Inactive Non-Prime Customers

Provide **5% cashback on orders below ₹1,000** to create an immediate purchase incentive and regain customer attention.

#### 3. Prime Conversion Incentive

Communicate the potential benefits of Prime membership through a simple value proposition. For example, show customers that **spending around ₹100 on groceries each month could provide savings and rewards of up to ₹900**, encouraging them to consider becoming a Prime member.

### Expected Outcome

The strategy is designed to:
* Re-engage inactive customers.
* Encourage former Prime customers to return.
* Increase purchase frequency among inactive Non-Prime customers.
* Drive conversions from Non-Prime to Prime membership.
* Re-establish long-term customer engagement.


## Need-Attention Segment (RFM Analysis)

As part of our customer segmentation using RFM analysis (Recency, Frequency, Monetary), we identify a "Need-Attention" segment — customers who show early warning signs of disengagement but still hold meaningful value, making them strong candidates for proactive retention efforts

| Condition                  | Customer Count | Interpretation |
|----------------------------|---------------:|----------------|
| R-Score > 7                | 77             | Customers who haven't transacted in a long time — at risk of churning |
| R-Score > 7 and F-Score > 6 | 4             | Previously frequent buyers who have now gone quiet — high-priority churn risk |
| M-Score > 5                | 348            | High-spending customers — valuable regardless of recent activity |
| M-Score > 5 and R-Score > 7 | 56           | High-value customers who have recently stopped transacting — urgent win-back priority |
| F-Score > 6                | 191            | Frequent buyers — loyal, habitual customers |

**Why This Segment Matters**

The overlap groups are the most critical here. Customers with high Monetary value but high Recency (M-Score > 5 and R-Score > 7) represent 56 customers who used to spend well but have gone inactive — these are high-value customers slipping away, and losing them would have a real revenue impact. Similarly, the 4 customers with both high Recency and high Frequency scores were once habitual buyers who have now stopped, signaling a sharp behavior change worth investigating.

**Recommended Action**
- Prioritize outreach to the 56 high-spend, high-recency customers first, since they carry the highest revenue risk.
- Personalized win-back offers (similar to the cashback/Prime membership strategy outlined earlier) can be used to re-engage this segment before they churn completely.
- Monitor the F-Score > 6 group (191 customers) as a healthy, loyal base — the goal here is retention, not reactivation.

---

# Conclusion

This project set out to understand why Share of Wallet on the co-branded credit card was declining, and it addressed the problem in three connected stages. First, RFM-based segmentation broke the 45,000-customer base into clear, actionable groups — from Champions and Loyal High-Value customers to At-Risk, Hibernating, and Needs-Attention segments — giving the business a shared language to talk about who its customers are and what stage of the relationship they're in. Second, predictive modeling was used to flag customers likely to have Low SoW, with Logistic Regression emerging as the stronger of the two models tested (56% recall, 71% precision on the test set), giving the business a practical way to shortlist customers worth prioritizing rather than treating everyone the same. Third, the segmentation and model output were translated into a concrete set of 11 targeted offers — coupons, cashback, points, festive promotions, and personalized spending targets — each mapped to the segment it serves best, so that every customer group has a clear next action rather than a generic offer.

Taken together, these three pieces form a practical, end-to-end approach: identify who is drifting away or underusing the card, predict who is most at risk before it becomes visible in the numbers, and act with an offer suited to that specific customer's behavior. The consistent finding across the analysis — that roughly one-third of customers in every segment have Low SoW, and a meaningful share of inactive customers were once engaged Prime members — points to a problem that is more about awareness and habit than genuine disinterest, which is an encouraging signal, since habits are easier to shift than opinions. With continued refinement of the model's classification threshold and real-world testing of the proposed offers, this framework gives XYZ Inc. and the ABC co-branded card a repeatable way to convert passive cardholders into engaged, card-first spenders.
