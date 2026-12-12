import yfinance as yf

def screen_undervalued(df_data, si, target_group, names):
    # Pull data from dataframe for querying in yfinance
    row = df_data.iloc[0]

    sector = row.get('Sector')
    pb_ratio = row.get('PB_Ratio')
    de_ratio = row.get('DE_Ratio')
    roe = row.get('RoE')
    revenue_growth = row.get('Revenue_Growth')
    gross_margin = row.get('Gross_Margin')
    ttm_pe = row.get('TTM_PE')
    f_pe = row.get('Forward_PE')

    if sector == "Financial Services":
        query = yf.EquityQuery('and', [
            yf.EquityQuery('is-in', ['exchange', 'NYQ', 'NMS', 'ASE', 'NCM']),
            yf.EquityQuery('is-in', [f'{si}', f"{target_group}"]),
            yf.EquityQuery('BTWN', ['pricebookratio.quarterly', 0, pb_ratio]),
            yf.EquityQuery('LT', ['totaldebtequity.lasttwelvemonths', de_ratio]),
            yf.EquityQuery('GTE', ['totalrevenues1yrgrowth.lasttwelvemonths', revenue_growth]),
            yf.EquityQuery('GTE', ['returnonequity.lasttwelvemonths',roe ]),
            yf.EquityQuery('GTE', ['altmanzscoreusingtheaveragestockinformationforaperiod.lasttwelvemonths', 2.8]),
        ])

    else:
        query = yf.EquityQuery('and', [
            yf.EquityQuery('is-in', ['exchange', 'NYQ', 'NMS', 'ASE', 'NCM']),
            yf.EquityQuery('is-in', [f'{si}', f"{target_group}"]),
            yf.EquityQuery('BTWN', ['pricebookratio.quarterly', 0, pb_ratio]),
            yf.EquityQuery('LT', ['totaldebtequity.lasttwelvemonths', de_ratio]),
            yf.EquityQuery('GTE', ['totalrevenues1yrgrowth.lasttwelvemonths', revenue_growth]),
            yf.EquityQuery('GTE', ['grossprofitmargin.lasttwelvemonths', gross_margin]),
            yf.EquityQuery('GTE', ['altmanzscoreusingtheaveragestockinformationforaperiod.lasttwelvemonths', 2.8]),
        ])

    custom_screen = yf.screen(query, size=100)
    custom_results = custom_screen['quotes']
    stock_dict = {names(stock): stock['symbol'] for stock in custom_results}
    print(f"Number of stocks returned: {custom_screen['total']}")
    print(stock_dict)
    return stock_dict