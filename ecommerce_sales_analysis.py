import numpy as np
#Genrating sample data and categories
Order_Id = np.arange(1001, 1501)
Customer_Id = np.random.randint(1,501,500)
Price = np.random.randint(350,12500,500)
Quantity = np.random.randint(0,50,500)
Discount = np.random.randint(0,41,500)
Rating = np.random.uniform(1, 5, 500)
Returned = np.random.randint(0,2,500)
categories = np.array([
    "Electronics",
    "Fashion",
    "Books",
    "Home",
    "Sports"
])


Category = np.random.choice(categories, len(Order_Id))
Revenue = Price*Quantity
Final_Revenue = Revenue - (Revenue * Discount / 100)


#using function for calculating total revenue,average order value etc
Total_RevenueBeforeDiscount = np.sum(Revenue)
Total_Revenue_AfterDicount = np.sum(Final_Revenue)
Average_RevenueBeforeFicount = np.mean(Revenue)
Average_RevenueAfterDicount = np.mean(Final_Revenue)
HighestValue_Order = np.max(Final_Revenue)
LowestValue_Order = np.min(Final_Revenue)
MedianOrder_Value = np.median(Final_Revenue)
OrderVary = np.std(Final_Revenue)
Order_Percedntile = np.percentile(Final_Revenue, 90)
Total_Product_Sold = np.sum(Quantity)
Averaage_Quantity  = np.mean(Quantity)
Largest_Quantity = np.max(Quantity)


#Filtering data
Orders = np.where(Final_Revenue>Average_RevenueAfterDicount)
Size_GreaterAverage_Value = Final_Revenue[Orders]  #Order which have greater value than average

index = np.argwhere(Final_Revenue>100000).flatten()
Premimum_Customers = Customer_Id[index] #Filtering customer who have order value >100,000

Discount_Index = np.argwhere(Discount>30).flatten()
Order_Disocunt = Order_Id[Discount_Index] #Filtering Orders who got Discount>30%

Rating_Index = np.argwhere(Rating>4.5).flatten()
Rating_Order = Order_Id[Rating_Index] #Filtering order who have rating >4.5

Returned_Index = np.argwhere(Returned==1).flatten()
Orders_Returned = Order_Id[Returned_Index] # Filtering orders which were returned

Electronics_index = np.argwhere(Category=="Electronics")
Orders_Electronics = Order_Id[Electronics_index] # orders belonging to Electronic cateogory

Books_index = np.argwhere(Category=="Books")
Orders_Books = Order_Id[Books_index] # orders belonging Books cateogory

Mix_OrderIndex = np.argwhere((Rating>4.5) & (Discount>30)).flatten()
Mix_Order = Order_Id[Mix_OrderIndex]

Mix_OrderIndex2 = np.argwhere((Returned==1) | (Discount>30)).flatten()
MixOrder2 = Order_Id[Mix_OrderIndex2]

Quantity_index = np.argwhere(Quantity>10).flatten()
Order_Quantity = Order_Id[Quantity_index]

# Category Analysis
Total_Orders_For_Each_Category = np.unique(Category, return_counts=True)

#Calculating total revenue  and Average order value for each Category
#Fitering the category with highest reveneu

Revenue_Electronics = Final_Revenue[Electronics_index]
Total_Revenue_Electronics = np.sum(Revenue_Electronics)

Fashion_index = np.argwhere(Category=="Fashion").flatten()
Revenue_Fashion = Final_Revenue[Fashion_index]
Total_Revenue_Fashion = np.sum(Revenue_Fashion)

Revenue_Books = Final_Revenue[Books_index]
Total_Revenue_Books = np.sum(Revenue_Books)

Home_index = np.argwhere(Category=="Home").flatten()
Revenue_Home = Final_Revenue[Home_index]
Total_Revenue_Home = np.sum(Revenue_Home)

Sports_index = np.argwhere(Category=="Sports").flatten()
Revenue_Sports = Final_Revenue[Sports_index]
Total_Revenue_Sports = np.sum(Revenue_Sports)

Average_OrderValue_Electronics = np.mean(Revenue_Electronics)
Average_OrderValue_Fashion = np.mean(Revenue_Fashion)
Average_OrderValue_Books = np.mean(Revenue_Books)
Average_OrderValue_Home = np.mean(Revenue_Home)
Average_OrderValue_Sports = np.mean(Revenue_Sports)


Category_Revenue = np.array([Total_Revenue_Electronics,Total_Revenue_Fashion,Total_Revenue_Books,Total_Revenue_Home,Total_Revenue_Sports])
Index_Max_Category_Revneue = np.argmax(Category_Revenue)
Max_Revenue_Category = categories[Index_Max_Category_Revneue] 

#Calculating  Average rating for each Category
#Fitering the category with highest Rating

Rating_Electronics= Rating[Electronics_index]
Electronics_average_rating = np.mean(Rating_Electronics)

Rating_Fashion= Rating[Fashion_index]
Fashion_average_rating = np.mean(Rating_Fashion)

Rating_Books= Rating[Books_index]
Books_average_rating = np.mean(Rating_Books)

Rating_Home= Rating[Home_index]
Home_average_rating = np.mean(Rating_Home)

Rating_Sports= Rating[Sports_index]
Sports_average_rating = np.mean(Rating_Sports)

Category_AverageOrder_Rating = np.array([Electronics_average_rating,Fashion_average_rating,
                                         Books_average_rating,Home_average_rating,Sports_average_rating])

Index_HighestRating_Category = np.argmax(Category_AverageOrder_Rating)
HighestRating_Category = categories[Index_HighestRating_Category]

#Calculating Average order Return for each Category
#Fitering the category with highest Returns


Returned_Electronics= Returned[Electronics_index]
Electronics_average_returned = np.sum(Returned_Electronics)

Returned_Fashion= Returned[Fashion_index]
Fashion_average_returned = np.sum(Returned_Fashion)

Returned_Books= Returned[Books_index]
Books_average_returned = np.sum(Returned_Books)

Returned_Home= Returned[Home_index]
Home_average_returned = np.sum(Returned_Home)

Returned_Sports= Returned[Sports_index]
Sports_average_returned = np.sum(Returned_Sports)

Average_returned_Category= np.array([Electronics_average_returned,Fashion_average_returned,Books_average_returned,
                                     Home_average_returned,Sports_average_returned])
Index_Highest_Average_returned_Category = np.argmax(Average_returned_Category)
Highest_Average_returned_Category = categories[Index_Highest_Average_returned_Category]


print(f"""
==================================================
           E-COMMERCE SALES ANALYTICS REPORT
==================================================

General Statistics
------------------
Total Orders: {len(Order_Id)}
Total Revenue: ${Total_Revenue_AfterDicount:.2f}
Average Order Value: ${Average_RevenueAfterDicount:.2f}
Highest Order Value: ${HighestValue_Order:.2f}
Lowest Order Value: ${LowestValue_Order:.2f}

Category Analysis
-----------------
Electronics Revenue: ${Total_Revenue_Electronics:.2f}
Fashion Revenue: ${Total_Revenue_Fashion:.2f}
Books Revenue: ${Total_Revenue_Books:.2f}
Home Revenue: ${Total_Revenue_Home:.2f}
Sports Revenue: ${Total_Revenue_Sports:.2f}

Best Revenue Category: {Max_Revenue_Category}
Highest Rated Category: {HighestRating_Category}
Most Returned Category: {Highest_Average_returned_Category}

==================================================
""")