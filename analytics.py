import numpy as np 



def calculate_daily_returns(price_list):
    prices= np.array(price_list)
    pct_change = (prices[1:] - prices[:-1]) / prices[:-1]
    return pct_change



def generate_correlation_matrix(*price_lists) : 
    arrs = np.vstack(price_lists)
    return np.corrcoef(arrs)


def get_volatility_spikes(price_list , percentage_threshold) : 
    returns = calculate_daily_returns(price_list)
    return returns[np.abs(returns)>percentage_threshold]