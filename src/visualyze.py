def num_to_cat(x):
    
    if x <= 7:
        x ="0_to_1_week"
    elif 8 < x <= 14:
        x = "1_to_2_week"
    elif 15<x<=21:
        x = "2_to_3_week"
    elif 22<x<=28:
        x = "3_to_4_week"
    else:
        x = 'more_than_a_month'
    return x
        