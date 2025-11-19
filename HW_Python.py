from math import ceil

class Locality:
    def __init__(self, name, locality_coeficient):
        self.name = name
        self.locality_coeficient = locality_coeficient

class Property:
    def __init__(self, locality):
        self.locality = locality

class Estate(Property):
    def __init__(self, locality, area, estate_type):
        super().__init__(locality)
        self.area= area
        self.estate_type = estate_type

    def estate_coeficient(self):
        if self.estate_type == "land":
                return 0.85
        elif self.estate_type == "building site":
                return 9
        elif self.estate_type == "forrest":
                return 0.35
        elif self.estate_type == "garden":
                return 2
        else:
            return 0

    def calculate_tax(self):
        est_coef = self.estate_coeficient() 
        tax = self.area * est_coef * self.locality.locality_coeficient
        return ceil(tax)

class Residence(Property):
    def __init__(self, locality, area, commercial):
        super().__init__(locality)
        self.area = area
        self.commercial = commercial

    def calculate_tax(self):
        tax = self.area * self.locality.locality_coeficient * 15 
        if self.commercial == "True": 
            tax = tax * 2
        tax = ceil(tax)
        return tax

