from django.db import models

class Account(models.Model):
    name = models.CharField(max_length=100)
    _balance = models.FloatField(default=0.0)

    #Instance Methods
    def display_info(self):
        return f"Account of {self.name} has balance {self._balance}"
    
    def __str__(self):
        return self.display_info()
    
    #Behavior Methods
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            self.save()
            return f"You have deposited {amount}. Your new balance is {self._balance}"
        else:
            return "Deposit amount must be greater than 0."
    
    def withdraw(self, amount):
        if amount > 0:
            if self._balance >= amount:
                self._balance -= amount
                self.save()
                return f"You have withdrawn {amount}. Your new balance is {self._balance}"
            else:
                return "Insufficient funds for withdrawal."

    #Getters and Setters
    def get_balance(self):
        return self._balance
    
    def set_balance(self, amount):
        if amount >= 0:
            return f"Balance has been set to {self._balance}"
        self._balance = amount
        self.save()

        return  f"Balance set to {self._balance}"