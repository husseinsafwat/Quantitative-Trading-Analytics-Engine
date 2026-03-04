from abc import ABC , abstractmethod
import numpy as np 
class FinancialInstrument :
    
    
    @staticmethod
    def check_capital(letter) : 
        if letter >='A' and letter <='Z' : 
            return True 
        return False
    
    @staticmethod
    def check_sym(sym) : 
        flag1 = len(sym)<=5 and len(sym)>=3
        flag2 = np.sum([FinancialInstrument.check_capital(letter) for letter in sym])==len(sym)
        return flag1 and flag2
    
    def __init__(self , symbol_name , price_history) : 
        self.symbol = symbol_name 
        self.__price_history = price_history
    
    
    @property
    def symbol(self ) : 
        return self.__symbol 

    @symbol.setter
    def symbol(self , sym) : 
        if self.check_sym(sym) : 
            self.__symbol = sym 
        else : 
            print('input is invalid')
            
    @property 
    def current_price(self) : 
        try : 
            return self.__price_history[-1]
        except IndexError as e : 
            print(e)
    
    
    def calculate_risk(self) : 
        raise("NotImplemented yet")
         
    
    
    def __str__(self) : 
        return f"Symbol name = {self.symbol} , current price = {self.current_price}"
            
        
        
        

    
    
    
class Stock(FinancialInstrument) : 
    
    @staticmethod
    def is_market_open(date) : 
        if date <= "16:00" and date >= "09:30" : 
            return True 
        return False
    
    
    def __init__(self , company_name , sector ,sym , price_history) : 
        super().__init__(self , sym , price_history)
        self.__company_name = company_name 
        self.__sector = sector 
    
    
    def calculate_risk(self):
        return np.std(np.array(super().__dict__['__price_history']))
    

class Crypto(FinancialInstrument) : 
    TOTAL_CRYPTO_ASSETS = 0 
    
    def __init__(self , network_fee) : 
        self.__network_fee = network_fee 
        TOTAL_CRYPTO_ASSETS+=1
    
    @classmethod
    def get_total_assets(cls) : 
        return cls.TOTAL_CRYPTO_ASSETS
    
        
    