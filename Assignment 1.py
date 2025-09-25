print("...Example of Counties in Kenya bordering the Indian Ocean...")

countyCode = ['1=Mombasa', '2=Kwale', '3=Malindi']


print("\n This is a List of some Counties in Kenya bordering the Indian Ocean:[County Code=County Name]")
for county in countyCode:
    print(countyCode)

print("Enter county Code:")

countyCode = input("Enter your choice (1, 2, or 3) ")
if countyCode =='1':
    print("\n These are sub Counties in County of Mombasa")
    subcountyNameMsa = ['1 = Changamwe','2 = Kisauni','3 = Jomvu','4 = Likoni','5 = Mvita','6 = Nyali']

    for subcounty in subcountyNameMsa:
        print(subcounty)
    selected_subcounty = input("Choose your sub-county number (1, 2, 3, 4, 5, or 6): ")

subcounty_dict = {
    '1': 'Changamwe',
    '2': 'Kisauni',
    '3': 'Jomvu',
    '4': 'Likoni',
    '5': 'Mvita',
    '6': 'Nyali'
}

if selected_subcounty in subcounty_dict:
    print("\nYour selected sub-county is", subcounty_dict[selected_subcounty], "Sub-County")
else:
    print("You have selected the wrong sub-county number.")