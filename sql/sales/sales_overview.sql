SELECT
    COUNT(*) AS TotalRecords,
    SUM(SalesAmount) AS TotalRevenue,
    SUM(SalesQuantity) AS TotalQuantity,
    SUM(TotalCost) AS TotalCost,
    SUM(DiscountAmount) AS TotalDiscount,
    SUM(ReturnAmount) AS TotalReturns
FROM dbo.FactSales;