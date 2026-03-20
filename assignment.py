from abc import ABC, abstractmethod

class Weighable(ABC):
    @abstractmethod
    def shipping_cost(self):
        pass 

class Labelable(ABC):
    @abstractmethod
    def label(self):
        pass

class Parcel(Weighable, Labelable):
    def __init__(self, name, weight):
        self.name = name
        if weight < 0:
            raise ValueError(f"Invalid weight: {weight}")
        self.weight = weight 
    def shipping_cost(self):
        return round(self.weight * 0.50, 2)
    def label(self):
        return f"{self.name}: {self.weight:.2f}kg"

class FragileParcel(Parcel):
    def __init__(self, name, weight, surcharge):
        super().__init__(name, weight)
        self.surcharge = surcharge
    def shipping_cost(self):
        return round(self.weight * 0.50 + self.surcharge, 2)
    def label(self):
        return f"{self.name}: {self.weight:.2f}kg (fragile, +${self.surcharge:.2f})"
    
class OversizedParcel(Parcel):
    def __init__(self, name, weight, size_fee):
        super().__init__(name, weight)
        self.size_fee = size_fee
    def shipping_cost(self):
        return round(self.weight * 0.50 + self.weight * self.size_fee, 2)
    def label(self):
        return f"{self.name}: {self.weight:.2f}kg (oversized, fee {self.size_fee * 100:.0f}%)"
    
class Envelope:
    def __init__(self, name, weight):
        self.name = name
        self.weight = weight
    def shipping_cost(self):
        return 1.00
    def label(self):
        return f"{self.name}: {self.weight:.2f}kg (envelope, flat rate)"
    
class ShippingManifest:
    def __init__(self):
        self.line_lst = []
    def add_line(self, description, cost):
        self.line_lst.append((description, cost))
    def print_manifest(self):
        for description, cost in self.line_lst:
            print(f" {description} | cost: ${cost:.2f}")

class ShipmentOrder:
    def __init__(self, sender_name):
        self.sender_name = sender_name
        self.parcel_lst = []
        self.shipping_manifest = ShippingManifest()
    def add_parcel(self, parcel):
        self.parcel_lst.append(parcel)
    def finalize(self):
        print(f"Shipment for {self.sender_name}")
        total_weight = 0
        total_cost = 0

        for parcel in self.parcel_lst:
            label = parcel.label()
            cost = parcel.shipping_cost()
            self.shipping_manifest.add_line(label, cost)
            total_cost += cost
            total_weight += parcel.weight
        self.shipping_manifest.print_manifest()
        print(f"Total Weight: {total_weight:.2f}kg")
        print(f"Total Cost: ${total_cost:.2f}")
        

    
order = ShipmentOrder('Sevara')

order.add_parcel(Parcel('Books', 3))
order.add_parcel(FragileParcel('Vase', 2, 5.00))
order.add_parcel(OversizedParcel('Furniture', 20, 0.25))
order.add_parcel(Envelope('Letter', 0.1))

try:
    order.add_parcel(Parcel('Bad Parcel', -2))

except ValueError as e:
    print(f'Skipped: {e}')

order.finalize()

try:
    w = Weighable()
except TypeError:
    print('Cannot instantiate abstract class')