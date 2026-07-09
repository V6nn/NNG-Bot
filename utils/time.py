def format_duration(total_seconds: int) -> str:
    days, remainder = divmod(total_seconds, 86400) # 86400 seconds in a day
    hours, remainder = divmod(remainder, 3600) # 3600 seconds in an hour
    minutes, seconds = divmod(remainder, 60) # 60 seconds in a minute
    
    parts = [] # Create an empty list to hold the formatted parts of the duration string.

    if days: # If the number of days is greater than 0, append the formatted string for days to the parts list.
        parts.append(f"{days}d") 
    if hours: # If the number of hours is greater than 0, append the formatted string for hours to the parts list.
        parts.append(f"{hours}h")
    if minutes: # If the number of minutes is greater than 0, append the formatted string for minutes to the parts list.
        parts.append(f"{minutes}m") 
    if seconds or not parts: # If the number of seconds is greater than 0 or if the parts list is empty (meaning total_seconds was 0), append the formatted string for seconds to the parts list.
        parts.append(f"{seconds}s")
    
    return " ".join(parts) # Join the parts list into a single string with spaces in between and return it as the formatted duration string.