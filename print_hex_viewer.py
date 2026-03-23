def print_hex_viewer(stream,byte_per_column,column_count,isBytes=False):
    column_width_counter = 0
    column_counter = 0
    
    #for the border
    column_width = byte_per_column*2
    total_width = column_count * column_width + (column_count - 1) * 4
    
    bytes_in_row = 0
    
    #upper border
    print("+" + "―" * total_width + "―"*8 + "+")

    #left border
    print("|    ", end="")
    
        
    if isBytes:
        stream = [format(int.from_bytes(b,"big"),'02x') for b in stream]
    else:
        stream = [format(b,'02x') for b in stream]
        
    for byte in stream:
        
        if column_width_counter == byte_per_column and column_counter < column_count:
            
            print("    ", end="")  
            column_width_counter = 0
            column_counter += 1
            
        if column_counter == column_count:
            
            #right border
            print("|")         
            #new left border
            print("|    ", end="") 
            
            column_counter = 0
            bytes_in_row = 0

        print(byte,end="")
        
        bytes_in_row+=1
        column_width_counter += 1
        
    
    missing_byte_count = (byte_per_column*column_count)-bytes_in_row
    
    
    byte_padding = " "*(missing_byte_count*2)
    column_counter += 1
    
    gap_padding = " "*(((column_count+1)*4)-(column_counter*4))
    
    print(byte_padding,end="")
    print(gap_padding,end="")
    print("|")

    #lower border
    print("+" + "―" * total_width + "―"*8 +"+")
