total_works=int(input("Enter total works: "))
class developer():
    def calculate(self):
        req=total_works/1
        print(req)

class senior_developer(developer):
    def calculate(self):
        req=total_works/2.5
        print(req)

class junior_developer(developer):
    def calculate(self):
        req=total_works/0.5
        print(req)

dev=developer()
senior_dev=senior_developer()
junior_dev=junior_developer()

dev.calculate()
senior_dev.calculate()
junior_dev.calculate()