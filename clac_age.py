
print("#"*80)
print(" You can Write The First Letter Or Full Name Of the Time Unit ".center(80, "#") )
print("#"*80)



age = input("please Write Your Age ").strip()

Unit = input("please Choose time Unit: Months, Weeks, Days ").strip().lower()


months = int(age) * 12 
weeks = months * 4 
days = int(age) * 365


if Unit == "months"or Unit =="m" :
    print( "You Choosed The Unit Months ")
    print(f"you lived For {months:,} Months. " )


elif Unit == "weeks" or Unit =="w":
    print( "You Choosed The Unit weeks  ")
    print(f"you lived For {weeks:,} weeks. " )


elif Unit == "days" or Unit =="d":
    print( "You Choosed The Unit days ")
    print(f"you lived For {days:,} days. " )




