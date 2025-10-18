"""
Level 2 Coding Challenge - Assignment 1

Ajar Dahal 7/14/2025
"""
import pandas as pd

def main():
    print("=" * 60)
    print("LEVEL 2 CODING CHALLENGE - ASSIGNMENT 1")
    print("=" * 60)
    
    print("\n1. Reading data from CSV file")

    try:
        df = pd.read_csv('customer_shopping_data.csv')
        print(f"  Successfully loaded {len(df):,} records with {len(df.columns)} columns")
        print(f"  Columns: {', '.join(df.columns)}")
    except FileNotFoundError:
        print(" Error: customer_shopping_data.csv file not found!")
        return
    except Exception as e:
        print(f" Error reading CSV file: {e}")
        return
    
    print("\n2. Counting population grouped by gender")

    genderCount = df['gender'].value_counts()
    print("Population by Gender:")
    for gender, count in genderCount.items():
        percentage = (count / len(df)) * 100
        print(f"  {gender}: {count:,} ({percentage:.1f}%)")
    
    print("\n3. Finding total sales grouped by gender")


    df['total_sales'] = df['quantity'] * df['price']
    
    salesByGender = df.groupby('gender')['total_sales'].sum()
    print("Total Sales by Gender:")
    for gender, sales in salesByGender.items():
        print(f"  {gender}: ${sales:,.2f}")
    
    print("\n4. Finding most used payment method")


    paymentCount = df['payment_method'].value_counts()
    mostUsedPayment = paymentCount.index[0]
    mostUsedCount = paymentCount.iloc[0]
    percentage = (mostUsedCount / len(df)) * 100
    
    print("Payment Method Usage:")
    for method, count in paymentCount.items():
        pct = (count / len(df)) * 100
        print(f"  {method}: {count:,} ({pct:.1f}%)")
    
    print(f"\nMost used payment method: {mostUsedPayment} ({mostUsedCount:,} transactions, {percentage:.1f}%)")
    
    print("\n5. Finding day with the most sales")

    # Converting invoice_date to datetime
    df['invoice_date'] = pd.to_datetime(df['invoice_date'], format='%d/%m/%Y')
    
    dailySales = df.groupby('invoice_date')['total_sales'].sum()
    
    maxSalesDay = dailySales.idxmax()
    maxSalesAmount = dailySales.max()
    
    print(f"Day with the most sales: {maxSalesDay.strftime('%B %d, %Y')}")
    print(f"Total sales on that day: ${maxSalesAmount:,.2f}")
    print("\n")


if __name__ == "__main__":
    main()
