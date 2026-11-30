"""Line items the panel needs, and the us-gaap tags that can supply each one.

Each concept lists tags in priority order. For a firm and period, the panel
takes the first tag in the list that has a value. Firms choose their own tags
and change them over time, so one concept needs several.

FLOW concepts cover a span of time (a quarter, or a year to date).
STOCK concepts are balances at a date.
"""

FLOW = {
    "revenue": [
        "Revenues",
        "RevenueFromContractWithCustomerExcludingAssessedTax",
        "RevenueFromContractWithCustomerIncludingAssessedTax",
        "SalesRevenueNet",
        "SalesRevenueGoodsNet",
        "SalesRevenueServicesNet",
        "RevenuesNetOfInterestExpense",
    ],
    "cost_of_revenue": [
        "CostOfRevenue",
        "CostOfGoodsAndServicesSold",
        "CostOfGoodsSold",
        "CostOfServices",
    ],
    "gross_profit": ["GrossProfit"],
    "sga": ["SellingGeneralAndAdministrativeExpense"],
    "sales_marketing": ["SellingAndMarketingExpense"],
    "selling": ["SellingExpense"],
    "marketing": ["MarketingExpense"],
    "general_admin": ["GeneralAndAdministrativeExpense"],
    "rd": [
        "ResearchAndDevelopmentExpense",
        "ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost",
        "ResearchAndDevelopmentExpenseSoftwareExcludingAcquiredInProcessCost",
    ],
    "operating_expenses": ["OperatingExpenses"],
    "costs_and_expenses": ["CostsAndExpenses"],
    "operating_income": ["OperatingIncomeLoss"],
    "net_income": ["NetIncomeLoss", "ProfitLoss"],
    "interest_expense": [
        "InterestExpense",
        "InterestExpenseNonoperating",
        "InterestAndDebtExpense",
        "InterestExpenseDebt",
    ],
    "depreciation_amortization": [
        "DepreciationDepletionAndAmortization",
        "DepreciationAndAmortization",
        "DepreciationAmortizationAndAccretionNet",
    ],
    "stock_compensation": ["ShareBasedCompensation"],
    "capex": [
        "PaymentsToAcquirePropertyPlantAndEquipment",
        "PaymentsToAcquireProductiveAssets",
    ],
    "operating_cash_flow": [
        "NetCashProvidedByUsedInOperatingActivities",
        "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations",
    ],
    "repurchases": [
        "PaymentsForRepurchaseOfCommonStock",
        "PaymentsForRepurchaseOfEquity",
    ],
    "dividends": ["PaymentsOfDividendsCommonStock", "PaymentsOfDividends"],
}

STOCK = {
    "total_assets": ["Assets"],
    "total_liabilities": ["Liabilities"],
    "equity": [
        "StockholdersEquity",
        "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest",
    ],
    "cash": [
        "CashAndCashEquivalentsAtCarryingValue",
        "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents",
    ],
    "ppe_net": ["PropertyPlantAndEquipmentNet"],
    # Debt pieces. total_debt is assembled from these in build_panel.py.
    "debt_combined": ["DebtLongtermAndShorttermCombinedAmount"],
    "long_term_debt_total": ["LongTermDebt", "LongTermDebtAndCapitalLeaseObligationsIncludingCurrentMaturities"],
    "long_term_debt_noncurrent": ["LongTermDebtNoncurrent", "LongTermDebtAndCapitalLeaseObligations"],
    "long_term_debt_current": ["LongTermDebtCurrent", "LongTermDebtAndCapitalLeaseObligationsCurrent"],
    "debt_current": ["DebtCurrent"],
    "short_term_borrowings": ["ShortTermBorrowings"],
    "commercial_paper": ["CommercialPaper"],
}

ALL_TAGS = sorted({t for tags in list(FLOW.values()) + list(STOCK.values()) for t in tags})

# Quarterly and annual reports, their amendments, and transition-period reports.
FORMS = ["10-Q", "10-K", "10-Q/A", "10-K/A", "10-QT", "10-KT"]
