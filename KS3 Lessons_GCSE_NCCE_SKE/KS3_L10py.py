#Calculate entrance fees
# Prices and categories are displayed to the user
print("Swimmers: Adult, Teenager, Senior")
regularSwim = 5  # Regular swim fee

# Input is taken for swim category
guest = input("Please enter swim category: ")

# Check if the guest is a Teenager or a Senior, who can swim for free
if guest == "Teenager" or guest == "Senior":
  print("Swim for free")
else:
  # If not Teenager or Senior, check for swim card
  card = input("Do you have a swim card?")
  # If the guest has a swim card, they pay half price
  if card == "Yes":
    print("£", regularSwim * 0.50, "please.")
  # If no swim card, the regular fee applies
  else:
    print("£", regularSwim, "please")
