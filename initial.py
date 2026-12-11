def rules():
    rule_type = input("How do you want the product to be monitored? (1 for specific discount level, 2 for any discount): ")
    try:
        rule_type = int(rule_type)
        if rule_type not in [1, 2]:
            raise ValueError("Invalid input. Please enter 1 or 2.")
        return rule_type
    except:
        print("Invalid input. Please enter a number.")
        return rules()
    
if __name__ == "__main__":
    print(200)