# Strings
# Strings in python are immutable 

""" name = "Sasha"
color = 'Gold'
print("Name: " + name + ", Favorite color: " + color) """



""" def replace_domain(email, old_domain, new_domain):
  if "@" + old_domain in email:
    index = email.index("@" + old_domain)
    new_email = email[:index] + "@" + new_domain
    return new_email
  return email """

# String methods 
# Strip method removes whitespaces beside the string
""" " yes ".strip()
" yes ".lstrip()
" yes ".rstrip() """

# join() method 
""" " ".join(["This", "is", "a", "phrase", "joined", "by", "spaces"])
"...".join(["This", "is", "a", "phrase", "joined", "by", "triple", "dots"]) """

# split()method
""" "This is another example".split() """


# formatting strings 

""" price = 7.5
with_tax = price * 1.09
print(price, with_tax)
print("Base price: ${:.2f}. With Tax: ${:.2f}".format(price, with_tax)) """


""" def to_celsius(x):
  return (x-32)*5/9

for x in range(0,101,10):
  print("{:>3} F | {:>6.2f} C".format(x, to_celsius(x))) """