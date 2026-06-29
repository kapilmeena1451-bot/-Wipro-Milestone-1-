try:
    file_name = input("Enter the file name: ")
    
    # Add .txt extension if not provided
    if not file_name.endswith(".txt"):
        file_name = file_name + ".txt"
    
    try:
        with open(file_name, 'r') as f:
            lines = f.readlines()
        
        # Strip whitespace from each line
        lines = [line.strip() for line in lines]
        
        # Parse sections separated by blank lines
        sections = []
        current_section = []
        
        for line in lines:
            if line == "":
                if current_section:
                    sections.append(current_section)
                    current_section = []
            else:
                current_section.append(line)
        
        if current_section:
            sections.append(current_section)
        
        # Section 0: paid items
        # Section 1: free items (if more than 2 sections, else section 1 is discount)
        # Last section: discount line
        
        paid_items = []
        free_items = []
        discount = 0
        
        if len(sections) == 2:
            # Section 0: paid items, Section 1: discount
            paid_items = sections[0]
            discount_line = sections[1][0]
        elif len(sections) == 3:
            # Section 0: paid items, Section 1: free items, Section 2: discount
            paid_items = sections[0]
            free_items = sections[1]
            discount_line = sections[2][0]
        else:
            print("Unexpected file format.")
            exit()
        
        # Parse discount
        discount_parts = discount_line.split()
        discount = int(discount_parts[1])
        
        # Count paid items and calculate total
        num_paid = len(paid_items)
        total_amount = 0
        
        for item_line in paid_items:
            parts = item_line.split()
            price = int(parts[1])
            total_amount += price
        
        # Count free items
        num_free = len(free_items)
        
        # Total items purchased (paid only, free items are bonus)
        total_items = num_paid
        
        # Calculate final amount
        final_amount = total_amount - discount
        
        print(f"No of items purchased: {total_items}")
        print(f"No of free items: {num_free}")
        print(f"Amount to pay: {total_amount}")
        print(f"Discount given: {discount}")
        print(f"Final amount paid: {final_amount}")
    
    except FileNotFoundError:
        print(f"Error: The file '{file_name}' was not found.")
    except ValueError as e:
        print(f"Error: Invalid data format in file - {e}")
    except IndexError as e:
        print(f"Error: Missing data in file - {e}")

except KeyboardInterrupt:
    print("\nProgram interrupted by user.")