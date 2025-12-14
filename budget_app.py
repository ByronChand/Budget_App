class Category:

    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=''):
        self.ledger.append({'amount': amount, 'description': description}) # adding amount and description to the ledger
    
    def withdraw(self, amount, description=''):
        if not self.check_funds(amount): # uses check_funds() method to see if there's enough money in your account for withdrawal
            return False
        self.ledger.append({'amount': -amount, 'description': description}) # adds the current amount your trying to take out then subtracts it because it's -amount. the - in front of amount makes the number a negative.
        return True
    
    def get_balance(self):
        total = 0 # start balance at 0

        # you go through each item in the ledger. you get the value using the dictionary you created above in the {} items['amount'] will get the current value then add and assign it to the total variable.
        for items in self.ledger: 
            total += items['amount']
        return total

    def transfer(self, amount, category):
        if not self.check_funds(amount): # uses check_funds() method to see if you have enough money in your account.
            return False
        self.withdraw(amount, f'Transfer to {category.name}') # if you have enough money it will use the withdraw() method to take your money and send it to the 'category' you want to send it to
        category.deposit(amount, f'Transfer from {self.name}') # Uses deposit() method to deposit your money to the chosen 'category' account
        return True

    def check_funds(self, amount):
        return amount <= self.get_balance() # uses get_balance() method to get the full balance of account then checks to see if the amount you enter is greater than or equal to the amount

    def __str__(self):
        title = self.name.center(30, '*') + '\n' # Takes the nmae of the object. Puts it in the center of 30 * symbols and adds a newline then assigns all of it to title
        items = ''

        #
        for item in self.ledger:
            description = item['description'][:23].ljust(23) # the item['description'] will print the what the disctiption says. the [:23] makes it so that it's stops at 23 characters in length. .ljust(23) makes it so that the right side of the text has enough whitespaces so the characters add up to 23.
            amount = f'{item["amount"]:.2f}'.rjust(7) # item["amount"] gets the amount and :.2f makes it so that it has a max of 2 decimal places. .rjust(7) adds spaces to the left if it less than 7 characters wide. if it's above 7 characters, it will leave it alone.
            items += description + amount + '\n' # adds description and amount and adds a newline after. Concatenates and Assigns it to the items variable empty string

        total = f'Total: {self.get_balance():.2f}' # Uses get_balance to get the balance and gives it a max of 2 decimal places. prints "Total: balance"
        return title + items + total


def create_spend_chart(categories):
    
    spending = []
    total_spent = 0

    for category in categories:
        spent = 0

        # Goes through each item in category then sees if the number is less than 0. If money was spent, the number would be a negative so if the item is less than 0 it will change the - number to positive so that it can be added to how much was spent in spent variable.
        for item in category.ledger:
            if item['amount'] < 0:
                spent += -item['amount']
        spending.append(spent) # adding the specific value spent to the spending list
        total_spent += spent # adding number spent to the rest of the amount spent aka total_spent

    percentages = []
    for spent in spending:
        percent = int(round((spent / total_spent) * 100 // 10 * 10)) # calculates the percentage then rounds it by the nearest 10 using floor division first. once the floor division is complet, it will drop the remainder and multiple the answer to 10
        percentages.append(percent) # add percent calculated to the percentages list

    chart = 'Percentage spent by category\n'

    for level in range(100, -1, -10): # range is from 100 to 0 going down in increments of 10. each level will be 100, 90, 80, etc.
        chart += str(level).rjust(3) + '| ' # Turns level value into a string so it can properly concatenate to chart. .rjust(3) adds 3 whitespaces to the left if it's empty
        for percent in percentages:
            chart += 'o  ' if percent >= level else "   " # adds an 'o' if the percent is greater than or equal to the level otherwise if the percent is less than the level then it's left blank
        chart += '\n' #newline

    chart += '    ' + '-' * (len(categories) * 3 + 1) + '\n' # Adds a new lign and appends it to chart. the new line will print something like ========

    max_length = max(len(category.name) for category in categories) # used for text allignment. Get the length of each category name and use the max() statement to get the longest length. so text is alligned with the longest word.

    for i in range(max_length): # Use max_length or longest word from the categories for the range
        chart += '     ' # Adds 5 spaces so start of each row aligns under the chart bar
        
        # Use this to create category names and write the vertically under the chart.
        for j, category in enumerate(categories): # createes an index number for each category
            # if length is less than index, it will append the value that's in the index for category.name to chart
            if i < len(category.name):
                chart += category.name[i]
            else:
                chart += ' ' # adds space if index is greater than length of category.name
            chart += '  '  
        chart += '\n'


    return chart.rstrip('\n') # removes the next newline on the right.