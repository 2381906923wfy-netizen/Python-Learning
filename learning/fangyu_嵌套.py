while True:
        age = int(input('Your age is:'))
        if age >= 18:
            if age<= 30:
                level = int(input('You are identified as an adult. What is your level?'))
                if level >=3:
                    print('You can get the gift.')
                elif level <= 3:
                    working_year = int(input('Sorry, your level is too low to get the gift. Nut what is your working age?'))
                    if working_year >= 10:
                        print('You can get the gift.')
                    else:
                        print('Sorry, you do not meet the requirement of working year either.')
            else:
                print('Sorry, you do not meet the requirement of age.')
        else:
            print('You are unable to get the gift.')