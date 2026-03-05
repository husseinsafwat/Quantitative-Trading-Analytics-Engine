import csv 
import numpy as np 
import matplotlib.pyplot as plt 
class Protfolio : 
    
    @staticmethod 
    def calculate_transaction_fee(amount, transaction_type) : 
        try : 
            if(transaction_type=='BUY') : 
                return amount * .01 
            elif(transaction_type=='SELL') : 
                return amount * .02
        except ValueError as Error : 
            raise(Error)
        
        
        
    @classmethod
    def from_csv(cls , file_path) : 
        try : 
            with open('account_balance.csv' , mode = 'r' )  as file: 
                reader = csv.reader(file)
                next(reader)
                name = '' 
                balance = 0 
                for row in reader :
                    name = row[0]
                    balance = float(row[1])
                    print(name)
                    print(balance)
        
            return Protfolio(name , balance)
    
                    
            
        except FileNotFoundError as f : 
            raise(f)
    
    def __init__(self , owner_name , balance , holdings = {}) : 
        self.balance = balance 
        self.__owner_name = owner_name 
        self.__holdings = holdings
        
    
    
    @property
    def balance(self) : 
        return self._balance
    
    @balance.setter
    def balance(self , balance ) : 
        try : 
            balance = float(balance)
        except TypeError as error : 
            raise(error)
        
        if balance>=0.0 : 
            self._balance = balance 
        
        else :
            raise ValueError("Value Must be greater than or equal zero ")
        
        
    def buy_instrument(self, instrument, quantity) : 
        initial = quantity * instrument.current_price 
        cost= initial +  Protfolio.calculate_transaction_fee(initial , 'BUY')
        
        if (self.balance>=cost) : 
            if (self.__holdings.get(instrument.symbol , -1 ) ) : 
                self.__holdings[instrument.symbol] = cost 
            else :
                self.__holdings[instrument.symbol]+=cost 
        else : 
            print("the balance is not enough")
    
    
    def get_portfolio_value(self, current_prices_dict) : 
        return self.balance + np.sum(self.__holdings.values())
    
    def __add__(self , other)  : 
        balance = self.balance + other.balance 
        hold1 = self.__holdings
        hold2 = other.__holdings
        for key , value in hold1.items() : 
            if key in hold2.keys() : 
                hold2[key]+= value 
            else :
                hold2[key] = value
        return Protfolio('merged_owners' , balance , hold2)
    
    