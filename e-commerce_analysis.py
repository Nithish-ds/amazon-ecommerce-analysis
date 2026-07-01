import pandas as pd

def load_data(file):
    df = pd.read_csv(file)
    df.index = df.index + 1
    return df

def clean_data(df):

    print("-"*30)
    print("OVERVIEW OF DATA")
    print("-"*30)

    print("\nFIRST 5 RECORDS:")
    print(df.head())

    df["purchase_date"] = pd.to_datetime(df["purchase_date"], dayfirst=True)

    print("\nINFO OF THE DATA:")
    df.info()

    print("\nMISSING VALUES:")
    for column, value in df.isnull().sum().items(): print(f"{column}: {value}")

    print("\nDUPLICATE RECORDS:")
    print(df.duplicated().sum())

    print("\nINVALID PRICES:")
    print(df[df["price"] < 0].shape[0])

    print("\nINVALID RATINGS:")
    print(df[df["rating"] > 5].shape[0])

    df["revenue"] = df["final_price"]
    df["discount_amount"] = df["price"] - df["final_price"]
    df["month"] = df["purchase_date"].dt.month
    df["year"] = df["purchase_date"].dt.year

def sales_with_returns(df):

    print("-"*30)
    print("SALES WITH RETURNS")
    print("-"*30)

    print("\nREVENUE BY CATEGORY:")
    print(df.groupby("category")["revenue"].sum().sort_values(ascending=False).apply(lambda x: f"{x:,.2f}"))

    print("\nREVENUE BY SUBCATEGORY:")
    print(df.groupby("subcategory")["revenue"].sum().sort_values(ascending=False).apply(lambda x: f"{x:,.2f}"))

def remove_returns(df):

    return df[df["is_returned"] == False]

def sales_without_returns(df):

    print("-"*30)
    print("SALES WITHOUT RETURNS")
    print("-"*30)

    print(f"\nNon-Returned Orders: {len(df):,}")

    print("\nREVENUE BY CATEGORY:")
    print(df.groupby("category")["revenue"].sum().sort_values(ascending=False).apply(lambda x: f"{x:,.2f}"))

    print("\nREVENUE BY SUBCATEGORY:")
    print(df.groupby("subcategory")["revenue"].sum().sort_values(ascending=False).apply(lambda x: f"{x:,.2f}"))

def discount_analysis(df):

    print("-"*30)
    print("DISCOUNT ANALYSIS")
    print("-"*30)

    print("\nAVERAGE DISCOUNT % BY SUBCATEGORY:")
    print(df.groupby("subcategory")["discount"].mean().sort_values(ascending=False).round(2))

    print("\nTOTAL DISCOUNT AMOUNT BY SUBCATEGORY:")
    print(df.groupby("subcategory")["discount_amount"].sum().sort_values(ascending=False).apply(lambda x: f"{x:,.2f}"))

def brand_analysis(df):

    print("-"*30)
    print("BRAND ANALYSIS")
    print("-"*30)

    print("\n REVENUE BY BRANDS:")
    print(df.groupby("brand")["revenue"].sum().sort_values(ascending=False).apply(lambda x:f"{x:,.2f}"))

    print("\n NUMBER OF ORDERS BY BRANDS:")
    print(df["brand"].value_counts().sort_values(ascending=False))

    print("\n AVERAGE REVENUE PER ORDER:")
    print(df.groupby("brand")["revenue"].mean().sort_values(ascending=False).round(2))

    print("\n AVERAGE DISCOUNT FOR BRANDS:")
    print(df.groupby("brand")["discount"].mean().sort_values(ascending=False).round(2))

def rating_analysis(df):

    print('-'*30)
    print("RATING ANALYSIS")
    print("-"*30)

    print("\n AVERAGE RATING BY BRANDS:")
    print(df.groupby("brand")["rating"].mean().sort_values(ascending=False).round(2))

    print("\n NO OF REVIEWS BY BRANDS:")
    print(df.groupby("brand")["review_count"].sum().sort_values(ascending=False))

def location_analysis(df):

    print("-"*30)
    print("LOCATION WISE ANALYSIS")
    print("-"*30)

    print("\n HIGHEST ORDERS BY CITIES:")
    print(df["location"].value_counts().sort_values(ascending=False))

    print("\n AVERAGE DAYS FOR DELIVERY:")
    print(df.groupby("location")["shipping_time_days"].mean().sort_values(ascending=False).round(2))

def returns_analysis(df):

    print("-"*30)
    print("RETURN ANALYSIS")
    print("-"*30)

    print("\n RETURN RATE BY LOCATIONS:")
    print(df.groupby("location")["is_returned"].mean().sort_values(ascending=False).round(2))

    print("\n RETURN RATE BY BRANDS:")
    print(df.groupby("brand")["is_returned"].mean().sort_values(ascending=False).round(2))

def payment_and_device_analysis(df):

    print("-"*30)
    print("PAYMENT AND DEVICE ANALYSIS")
    print("-"*30)

    print("\n MOST OFTEN PAYMENT METHOD:")
    print(df["payment_method"].value_counts().sort_values(ascending=False))

    print("\n MOST OFTEN USED DEVICE:")
    print(df["device"].value_counts().sort_values(ascending=False))

def date_analysis(df):

    print("-"*30)
    print("DATE WISE ANALYSIS")
    print("-"*30)

    print("\n MOST SALES BY MONTHS:")
    print(df["month"].value_counts().sort_values(ascending=False))

    print("\n AVERAGE REVENUE PER ORDER BY MONTH:")
    print(df.groupby("month")["revenue"].mean().sort_values(ascending=False).round(2))

    print("\n REVENUE BY YEAR:")
    print(df.groupby("year")["revenue"].sum().apply(lambda x:f"{x:,.2f}"))

    print("\n AVERAGE REVENUE BY YEAR:")
    print(df.groupby("year")["revenue"].mean().round(2))

def seller_analysis(df):

    print("-"*30)
    print("SELLER ANALYSIS")
    print("-"*30)

    print("\n TOP 10 SELLERS BY NO OF ORDERS:")
    print(df["seller_id"].value_counts().sort_values(ascending=False).head(10))

    print("\n TOP 10 SELLERS BY REVENUE:")
    print(df.groupby("seller_id")["revenue"].sum().sort_values(ascending=False).head(10))

    print("\n  TOP 10 SELLERS BY AVERAGE SELLER RATING:")
    print(df.groupby("seller_id")["seller_rating"].mean().sort_values(ascending=False).head(10))
       
    print("\n STATISTICS IN SELLER RATINGS:")
    print(df["seller_rating"].describe().round(2))

    print("\n DISTRIBUTION IN SELLER RATINGS:")
    print(df.groupby(pd.cut(df["seller_rating"],bins=[2.5,3,3.5,4,4.5,5]))["revenue"].mean().round(2))


def main():

    df = load_data("amazon_ecommerce_1M.csv")
    clean_data(df)
    sales_with_returns(df)

    df_no_returns = remove_returns(df)

    df_no_returns.to_csv("amazon_no_returns.csv", index=False)

    sales_without_returns(df_no_returns)
    discount_analysis(df_no_returns)
    brand_analysis(df_no_returns)
    rating_analysis(df_no_returns)
    location_analysis(df_no_returns)
    returns_analysis(df)
    payment_and_device_analysis(df_no_returns)
    date_analysis(df_no_returns)
    seller_analysis(df_no_returns)

main()