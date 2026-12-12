def rules():
    rule_type = input("How do you want the product to be monitored? (1 for specific discount level, 2 for any discount): ")
    try:
        rule_type = int(rule_type)
        if rule_type not in [1, 2]:
            raise ValueError("Invalid input. Please enter 1 or 2.")
        if rule_type == 1:
            discount_level = input("Enter the specific discount level you want to monitor (e.g., 20 for 20% or more): ")
            try:
                discount_level = int(discount_level)
                if discount_level < 0 or discount_level > 100:
                    raise ValueError("Invalid input. Please enter a number between 0 and 100.")
                return (rule_type, discount_level)
            except ValueError:
                print("Invalid input. Please enter a number between 0 and 100.")
                return rules()
        return rule_type, None
    except:
        print("Invalid input. Please enter a number.")
        return rules()
    
if __name__ == "__main__":
    print(200)