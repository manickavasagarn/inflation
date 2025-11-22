# Inflation Projection Calculator with true Indian numbering format

def inr_format(num):
    num = int(num)
    s = str(num)
    
    # Handle last 3 digits
    if len(s) <= 3:
        return s
    
    last3 = s[-3:]
    rest = s[:-3]

    # Insert commas every 2 digits in the remaining part
    parts = []
    while len(rest) > 2:
        parts.append(rest[-2:])
        rest = rest[:-2]
    parts.append(rest)

    parts.reverse()
    return ",".join(parts) + "," + last3


def inflation_projection(start_year, end_year, inflation_percent, current_year, rs_now, interval):
    r = inflation_percent / 100
    data = []

    # Adjust current money back to start year
    years_back = current_year - start_year
    if years_back > 0:
        rs_start = rs_now / ((1 + r) ** years_back)
    else:
        rs_start = rs_now

    # Generate values
    year = start_year
    prev_value = None

    while year <= end_year:
        years_diff = year - start_year
        value = rs_start * ((1 + r) ** years_diff)

        if prev_value is None:
            percent_inc = "-"
        else:
            percent_inc = f"{((value - prev_value) / prev_value) * 100:.1f}%"

        data.append([year, round(value), percent_inc])
        prev_value = value
        year += interval

    return data


# -------------------------
# User Input
# -------------------------

start_year     = 2025
end_year       = 2080
inflation_rate = 6
current_year   = 2025
rs_now         = 40000
interval       = 1

result = inflation_projection(start_year, end_year, inflation_rate, current_year, rs_now, interval)

# -------------------------
# Output
# -------------------------

print("\nYear    Value (₹)            % Increase")
print("-----------------------------------------------")
for row in result:
    year, value, inc = row
    print(f"{year:<7} ₹{inr_format(value):<18} {inc}")
