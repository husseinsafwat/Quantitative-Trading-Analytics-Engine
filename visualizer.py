import numpy as np 
import matplotlib.pyplot as plt 
from analytics import calculate_daily_returns
def plot_financial_dashboard(dates, price_list) : 
    
    fig , (ax , ax2) = plt.subplots(1 , 2  , figsize = (10 , 8)) 
    ax.plot(dates , price_list , 'ro' )
    ax.axhline(np.mean(price_list) , color = 'green' )
    ax.set_title("Prices over Time")
    ax.set_xlabel("Date")
    ax.grid(True)
    ax.set_ylabel("Prices")
    
    returns = calculate_daily_returns(price_list)
    ax2.hist(returns , bins = 20 ) 
    ax2.set_title("volatility ditribution")
    ax2.set_xlabel("Returns")
    ax2.set_ylabel('Frequency')
    fig.subplots_adjust(left = .4)
    plt.tight_layout()
    plt.savefig("dashbord.png")
    plt.close()
    
    
    
